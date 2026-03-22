# doc_slide — AI Slide Generator

## Quick Start
```bash
pip install flask playwright Pillow
playwright install chromium
python app.py
# → http://localhost:5002
```

## How It Works
1. User describes presentation content in natural language
2. Claude edits `CURRENT_DECK` in `app.py` with slide data
3. Preview at http://localhost:5002 (arrow keys to navigate)
4. Export to PDF via the PDF Export button

## Theme Selection
**Always ask the user which theme to use before starting work.**

Available themes (set in `CURRENT_DECK["theme"]`):
- **`light_blue`** — Blue accent (#0052CC), modern sans-serif, recommended for business
- **`minimal`** — Black & white only, ultra-clean
- **`mckinsey`** — Navy blue, serif headlines, consulting style
- **`white_black`** — Charcoal with pink accent (#E84393), bold sans-serif

## Slide Data Structure
```python
CURRENT_DECK = {
    "theme": "light_blue",
    "title": "Presentation Title",
    "filename": "output_filename",  # PDF filename (without .pdf)
    "slides": [ ... ]
}
```

## Available Slide Types

### cover
```python
{
    "type": "cover",
    "category_label": "CATEGORY LABEL",    # small uppercase text
    "category": "Category Name",           # bold text below label
    "program_label": "PROGRAM LABEL",      # small text after divider
    "program": "Program Name",
    "title_lines": ["Line 1", "Line 2"],   # main title (list of lines)
    "subtitle_lines": ["Subtitle 1"],      # subtitle below accent line
    "cta": "CTA Badge Text",               # badge at bottom-left
    "cta_desc": "CTA description",
    "target_label": "Target Label",        # top-right label
    "target": "Target Value",              # top-right value
    "company": "Company Name",             # bottom-left
    "dept": "Department",
    "date": "2026.03",                     # bottom-right date badge
}
```

### content
Most versatile type. Auto-layouts based on section count: 1=full, 2=two-col, 3=three-col, 4+=four-col.
```python
{
    "type": "content",
    "header_left": "Section Name",
    "header_center": "Subtitle",
    "page_title": "Page Title",
    "highlight_box": {"label": "Label", "desc": "Description"},  # optional
    "sections": [
        {
            "title": "Section Title",
            "points": ["Point 1", "Point 2", "Point 3"],
        },
        # ... more sections
    ],
    "footer_right": "Document Title | Section",
    "page_num": 2,
}
```

### stats
Shows large metric values in a 2-column grid.
```python
{
    "type": "stats",
    "header_left": "Section",
    "header_center": "Subtitle",
    "page_title": "Page Title",
    "metrics": [
        {"value": "$240B", "label": "Market Size", "sublabel": "by 2028"},
        # ... up to 4 metrics
    ],
    "bottom_note": "Optional footnote text",
    "footer_right": "Document | Section",
    "page_num": 3,
}
```

### detail
Shows a list of topics with optional images or highlight cards at the bottom.
```python
{
    "type": "detail",
    "header_left": "Section",
    "header_center": "Subtitle",
    "page_title": "Page Title",
    "duration": "BADGE TEXT",              # top-right badge
    "color": "blue",                       # blue | green | orange | red
    "topics": ["Topic 1", "Topic 2"],      # numbered list
    "images": [                            # optional — OR use highlights
        {"src": "/uploads/image.png", "caption": "Caption"},
    ],
    "highlights": [                        # optional — OR use images
        {"title": "Title", "desc": "Description"},
    ],
    "footer_right": "Document | Section",
    "page_num": 4,
}
```

### budget
Shows a total value with horizontal bar chart rows.
```python
{
    "type": "budget",
    "header_left": "Budget",
    "header_center": "Subtitle",
    "page_title": "Page Title",
    "total": "$4.2M",
    "total_label": "Total Budget",
    "rows": [
        {"label": "Engineering", "amount": "$1.8M", "percent": 43},
    ],
    "footer_right": "Document | Section",
    "page_num": 5,
}
```

### agenda
Uses numbered entries in a 2-column grid. Best with mckinsey or white_black theme.
```python
{
    "type": "agenda",
    "section_label": "AGENDA",
    "section_title": "Table of Contents",
    "badge": "8 Sections",
    "entries": [                           # use "entries", NOT "items"
        {"num": 1, "title": "Section Title", "desc": "Description"},
    ],
    "footer_right": "Document | Agenda",
    "page_num": 2,
}
```

### cards
Shows items in a horizontal card row. Best with mckinsey or white_black theme.
```python
{
    "type": "cards",
    "header_left": "Section",
    "header_center": "Subtitle",
    "page_title": "Page Title",
    "cards": [
        {"num": 1, "title": "Card Title", "lines": ["Line 1", "Line 2"], "color": "blue", "badge": "Badge"},
    ],
    "bottom_text": "Optional bottom text",
    "footer_right": "Document | Section",
    "page_num": 3,
}
```

### closing
Shows effect/outcome cards in a 2-column grid. Best with mckinsey or white_black theme.
```python
{
    "type": "closing",
    "header_left": "Section",
    "page_title": "Page Title",
    "entries": [
        {"title": "Effect Title", "desc": "Description", "color": "blue"},
    ],
    "contact": "Contact info text",
    "footer_right": "Document | Section",
    "page_num": 10,
}
```

## Design Principles
- Content blocks fill the slide from top to bottom (minimize empty space)
- Sections render as rounded cards (light background, subtle border)
- Individual items render as white blocks inside cards
- Page titles are left-aligned and large (24px bold)
- For sparse content, use fewer sections with more points per section

## Important Notes
- **Jinja2 conflict**: Never use `items` as a dict key (conflicts with Python `dict.items()`). Use `entries` instead.
- **Slide dimensions**: 16:9 (960x540px preview, 338.67x190.5mm print)
- **Logo**: Replace `static/logo_placeholder.png` with your own logo
- **PDF export**: Requires Playwright + Chromium (`playwright install chromium`)
- **Theme support**: `agenda`, `cards`, `closing` types have full CSS only in mckinsey and white_black themes. For light_blue and minimal themes, use `content` type as a substitute.
- **Images**: Upload via `/api/upload-image` or place files in `uploads/` folder. Reference as `/uploads/filename.png`.
