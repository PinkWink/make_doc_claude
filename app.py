"""
doc_slide — AI-powered Slide Generator
- HTML slide preview (16:9 ratio)
- PDF export via Playwright
- 4 themes: light_blue, minimal, mckinsey, white_black
- 8 slide types: cover, content, stats, detail, budget, agenda, cards, closing
"""
from flask import Flask, render_template, request, jsonify, send_file, send_from_directory
import os, datetime, uuid, base64

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ============================================================
# Slide Data — Edit this to create your presentation
# ============================================================
CURRENT_DECK = {
    "theme": "light_blue",  # Options: light_blue | minimal | mckinsey | white_black
    "title": "AI Product Launch Strategy",
    "filename": "sample_presentation",
    "slides": [
        # 1. Cover
        {
            "type": "cover",
            "category_label": "STRATEGY PROPOSAL",
            "category": "Product Launch Plan",
            "program_label": "PREPARED BY",
            "program": "Strategy Team",
            "title_lines": ["AI Product", "Launch Strategy"],
            "subtitle_lines": ["Q3 2026 Go-to-Market Plan", "Internal Review"],
            "cta": "AI · ML · SaaS",
            "cta_desc": "Next-generation AI product launch",
            "target_label": "Audience",
            "target": "Executive Team",
            "company": "ACME Corp",
            "dept": "Product Strategy",
            "date": "2026.03",
        },
        # 2. Agenda (content type for broad theme support)
        {
            "type": "content",
            "header_left": "Agenda",
            "header_center": "Table of Contents",
            "page_title": "Agenda",
            "sections": [
                {
                    "title": "PART 1 — Strategy",
                    "points": [
                        "01. Market Overview — Industry trends & opportunity",
                        "02. Product Vision — Core value proposition",
                        "03. Target Segments — Customer profiles",
                    ],
                },
                {
                    "title": "PART 2 — Execution",
                    "points": [
                        "04. Go-to-Market Plan — Launch timeline",
                        "05. Budget & Resources — Investment breakdown",
                        "06. Expected Outcomes — KPIs & milestones",
                    ],
                },
            ],
            "footer_right": "AI Product Launch Strategy | Agenda",
            "page_num": 2,
        },
        # 3. Market Overview (content — 2 columns)
        {
            "type": "content",
            "header_left": "Market Overview",
            "header_center": "Industry Analysis",
            "page_title": "Market Overview",
            "sections": [
                {
                    "title": "Industry Trends",
                    "points": [
                        "AI market growing at 38% CAGR through 2030",
                        "Enterprise adoption accelerating across all sectors",
                        "Shift from custom models to AI-as-a-Service platforms",
                        "Increasing demand for vertical AI solutions",
                    ],
                },
                {
                    "title": "Competitive Landscape",
                    "points": [
                        "3 major players dominate horizontal AI platforms",
                        "Fragmented vertical market with niche opportunities",
                        "Open-source alternatives gaining traction",
                        "Key differentiator: domain-specific fine-tuning",
                    ],
                },
            ],
            "footer_right": "AI Product Launch Strategy | Market Overview",
            "page_num": 3,
        },
        # 4. Key Metrics (stats)
        {
            "type": "stats",
            "header_left": "Market Size",
            "header_center": "Key Metrics",
            "page_title": "Key Market Metrics",
            "metrics": [
                {"value": "$240B", "label": "Global AI Market", "sublabel": "by 2028 (est.)"},
                {"value": "38%", "label": "Annual Growth", "sublabel": "CAGR 2024-2030"},
                {"value": "72%", "label": "Enterprise Adoption", "sublabel": "Fortune 500"},
                {"value": "5.2x", "label": "ROI Multiple", "sublabel": "avg. AI investment"},
            ],
            "bottom_note": "Sources: Gartner, McKinsey Global Institute, IDC",
            "footer_right": "AI Product Launch Strategy | Market Size",
            "page_num": 4,
        },
        # 5. Product Vision (content — 3 columns)
        {
            "type": "content",
            "header_left": "Product Vision",
            "header_center": "Core Platform",
            "page_title": "Product Vision",
            "sections": [
                {
                    "title": "AI Engine",
                    "points": [
                        "Custom LLM fine-tuned for domain",
                        "Real-time inference < 100ms",
                        "Multi-modal input support",
                        "Continuous learning pipeline",
                    ],
                },
                {
                    "title": "Platform",
                    "points": [
                        "Cloud-native SaaS architecture",
                        "API-first design",
                        "Enterprise SSO & RBAC",
                        "SOC2 Type II compliant",
                    ],
                },
                {
                    "title": "Integration",
                    "points": [
                        "Pre-built connectors for 50+ tools",
                        "Webhook & event-driven workflows",
                        "SDK for Python, JS, Go",
                        "White-label embedding option",
                    ],
                },
            ],
            "footer_right": "AI Product Launch Strategy | Product Vision",
            "page_num": 5,
        },
        # 6. Launch Timeline (content with highlight_box — 4 columns)
        {
            "type": "content",
            "header_left": "Go-to-Market",
            "header_center": "Launch Timeline",
            "page_title": "Go-to-Market Timeline",
            "highlight_box": {"label": "Q3 2026", "desc": "Target launch date"},
            "sections": [
                {
                    "title": "Month 1 — Prep",
                    "points": [
                        "Beta program setup",
                        "Documentation & SDK",
                        "Sales enablement",
                    ],
                },
                {
                    "title": "Month 2 — Beta",
                    "points": [
                        "50 beta customers",
                        "Feedback collection",
                        "Performance tuning",
                    ],
                },
                {
                    "title": "Month 3 — Launch",
                    "points": [
                        "Public launch event",
                        "PR & media outreach",
                        "Partner announcements",
                    ],
                },
                {
                    "title": "Month 4+ — Scale",
                    "points": [
                        "Scale sales team",
                        "International expansion",
                        "Enterprise tier launch",
                    ],
                },
            ],
            "footer_right": "AI Product Launch Strategy | Timeline",
            "page_num": 6,
        },
        # 7. Technical Architecture (detail with highlights)
        {
            "type": "detail",
            "header_left": "Architecture",
            "header_center": "Technical Stack",
            "page_title": "Technical Architecture",
            "duration": "CLOUD-NATIVE STACK",
            "color": "blue",
            "topics": [
                "Kubernetes-based microservices on AWS/GCP",
                "GPU cluster for model inference (A100 / H100)",
                "Vector database for RAG (Retrieval-Augmented Generation)",
                "Real-time streaming with Apache Kafka",
                "Monitoring: Prometheus + Grafana + custom AI metrics",
            ],
            "highlights": [
                {"title": "Latency", "desc": "P99 inference < 200ms for all model sizes"},
                {"title": "Availability", "desc": "99.95% SLA with multi-region failover"},
                {"title": "Security", "desc": "End-to-end encryption, data isolation per tenant"},
            ],
            "footer_right": "AI Product Launch Strategy | Architecture",
            "page_num": 7,
        },
        # 8. Budget (budget type)
        {
            "type": "budget",
            "header_left": "Budget",
            "header_center": "Investment Plan",
            "page_title": "Budget Overview",
            "total": "$4.2M",
            "total_label": "Total Launch Investment",
            "rows": [
                {"label": "Engineering", "amount": "$1.8M", "percent": 43},
                {"label": "Sales & Marketing", "amount": "$1.2M", "percent": 29},
                {"label": "Infrastructure", "amount": "$800K", "percent": 19},
                {"label": "Operations", "amount": "$400K", "percent": 9},
            ],
            "footer_right": "AI Product Launch Strategy | Budget",
            "page_num": 8,
        },
        # 9. Team & Operations (content — 3 columns)
        {
            "type": "content",
            "header_left": "Team",
            "header_center": "Organization",
            "page_title": "Team & Operations",
            "sections": [
                {
                    "title": "Engineering",
                    "points": [
                        "12 engineers (ML + Platform)",
                        "2 ML research scientists",
                        "3 DevOps / SRE",
                        "1 Security engineer",
                    ],
                },
                {
                    "title": "Go-to-Market",
                    "points": [
                        "VP of Sales + 4 AEs",
                        "Product Marketing Manager",
                        "Developer Relations lead",
                        "Content & Community manager",
                    ],
                },
                {
                    "title": "Operations",
                    "points": [
                        "Customer Success team (3)",
                        "Technical Support (2)",
                        "Finance & Legal (2)",
                        "HR & Recruiting (1)",
                    ],
                },
            ],
            "footer_right": "AI Product Launch Strategy | Team",
            "page_num": 9,
        },
        # 10. Expected Outcomes (content — 3 columns)
        {
            "type": "content",
            "header_left": "Outcomes",
            "header_center": "Expected Results",
            "page_title": "Expected Outcomes",
            "sections": [
                {
                    "title": "Revenue Targets",
                    "points": [
                        "$500K ARR by end of Q4 2026",
                        "100+ paying customers in Year 1",
                    ],
                },
                {
                    "title": "Product Milestones",
                    "points": [
                        "50+ enterprise integrations",
                        "99.95% platform uptime SLA",
                    ],
                },
                {
                    "title": "Team Growth",
                    "points": [
                        "Scale to 40+ team members",
                        "Open 2 international offices",
                        "Build partner ecosystem (20+)",
                    ],
                },
            ],
            "footer_right": "AI Product Launch Strategy | Outcomes",
            "page_num": 10,
        },
    ],
}


# ============================================================
# Routes
# ============================================================
@app.route("/")
def index():
    return render_template("viewer.html", deck=CURRENT_DECK)


@app.route("/slides-only")
def slides_only():
    """Render slides only (for PDF export)"""
    return render_template("slides_print.html", deck=CURRENT_DECK)


@app.route("/api/export-pdf", methods=["POST"])
def export_pdf():
    """Export HTML slides to PDF via Playwright"""
    try:
        from playwright.sync_api import sync_playwright

        pdf_filename = CURRENT_DECK["filename"] + ".pdf"
        pdf_path = os.path.expanduser(f"~/Downloads/{pdf_filename}")

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto("http://localhost:5002/slides-only", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.pdf(
                path=pdf_path,
                width="338.67mm",
                height="190.5mm",
                print_background=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            )
            browser.close()

        return jsonify({"status": "ok", "path": pdf_path, "message": f"PDF saved: {pdf_path}"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/upload-image", methods=["POST"])
def upload_image():
    """Upload image (multipart or base64 data URL)"""
    if request.is_json:
        data = request.json
        data_url = data.get("dataUrl", "")
        if not data_url or "," not in data_url:
            return jsonify({"status": "error", "message": "Invalid image"}), 400
        header, b64data = data_url.split(",", 1)
        ext = "png"
        if "jpeg" in header or "jpg" in header:
            ext = "jpg"
        elif "gif" in header:
            ext = "gif"
        elif "webp" in header:
            ext = "webp"
        filename = f"{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}.{ext}"
        filepath = os.path.join(UPLOAD_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(base64.b64decode(b64data))
        return jsonify({"status": "ok", "filename": filename, "url": f"/uploads/{filename}"})

    if "file" not in request.files:
        return jsonify({"status": "error", "message": "No file provided"}), 400
    file = request.files["file"]
    if not file.filename:
        return jsonify({"status": "error", "message": "No filename"}), 400
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else "png"
    if ext not in ("png", "jpg", "jpeg", "gif", "webp", "bmp", "svg"):
        return jsonify({"status": "error", "message": "Unsupported image format"}), 400
    filename = f"{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}.{ext}"
    filepath = os.path.join(UPLOAD_DIR, filename)
    file.save(filepath)
    return jsonify({"status": "ok", "filename": filename, "url": f"/uploads/{filename}"})


@app.route("/uploads/<filename>")
def serve_upload(filename):
    """Serve uploaded images"""
    return send_from_directory(UPLOAD_DIR, filename)


@app.route("/logo")
def logo():
    return send_file(os.path.join(BASE_DIR, "static", "logo_placeholder.png"), mimetype="image/png")


if __name__ == "__main__":
    print("\n  doc_slide — Slide Preview Server")
    print("  http://localhost:5002\n")
    app.run(debug=True, port=5002, use_reloader=True)
