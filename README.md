# doc_slide

A slide/presentation generator that creates beautiful HTML slides with PDF export. Designed for use with [Claude Code](https://claude.ai/claude-code) for AI-assisted slide creation.

## Features

- **8 slide types**: cover, content, stats, detail, budget, agenda, cards, closing
- **4 themes**: light_blue, minimal, mckinsey, white_black
- **Live preview** with keyboard navigation (arrow keys)
- **PDF export** via Playwright + Chromium
- **Image upload** support (drag & drop or API)
- **AI-assisted**: Describe your presentation in natural language, Claude Code generates the slides

## Quick Start

```bash
# Install dependencies
pip install flask playwright Pillow
playwright install chromium

# Run the server
python app.py
# → Open http://localhost:5002
```

## Usage

### With Claude Code (Recommended)

1. Open this project folder in Claude Code
2. Tell Claude what presentation you want to create:
   > "Create a 10-slide pitch deck for a SaaS startup targeting enterprise customers"
3. Claude will ask which theme you prefer and generate the slides
4. Preview at http://localhost:5002
5. Iterate on content and design
6. Export to PDF when satisfied

### Manual Editing

Edit `CURRENT_DECK` in `app.py`:

```python
CURRENT_DECK = {
    "theme": "light_blue",      # light_blue | minimal | mckinsey | white_black
    "title": "My Presentation",
    "filename": "my_slides",
    "slides": [
        {"type": "cover", ...},
        {"type": "content", ...},
        # ...
    ],
}
```

See `CLAUDE.md` for complete documentation of all slide types and fields.

## Themes

| Theme | Style | Best For |
|-------|-------|----------|
| `light_blue` | Blue accent, modern sans-serif | Business proposals, tech decks |
| `minimal` | Black & white, ultra-clean | Academic, minimalist presentations |
| `mckinsey` | Navy blue, serif headlines | Consulting, executive reports |
| `white_black` | Charcoal + pink accent | Creative, startup pitches |

## Slide Types

| Type | Description | Columns |
|------|-------------|---------|
| `cover` | Title slide with company info | — |
| `content` | Flexible text sections | 1-4 auto |
| `stats` | Large metric values | 2x2 grid |
| `detail` | Topic list + images/highlights | — |
| `budget` | Total + horizontal bar chart | — |
| `agenda` | Numbered section list | 2-col grid |
| `cards` | Horizontal card row | flexible |
| `closing` | Outcome/effect cards | 2-col grid |

## Customization

### Logo
Replace `static/logo_placeholder.png` with your own logo image.

### PDF Export
Click the "PDF Export" button in the viewer, or call the API:
```bash
curl -X POST http://localhost:5002/api/export-pdf
```

## License

MIT
