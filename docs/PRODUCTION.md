# Production tools

## PDF
Recommended: semantic HTML/CSS rendered by Playwright Chromium. Keep HTML/CSS and assets alongside the PDF. Inspect page count, clipping, missing glyphs, broken images and page breaks. Optional setup:
```bash
python -m pip install playwright
python -m playwright install chromium
```
Never claim visual QA unless pages were rendered and inspected.

## XLSX/DOCX
Use openpyxl and python-docx when available. Test formulas, editable fields, number formats, sheet names and file opening. Keep source Markdown where practical.

## Landing page
Use Node.js 20+ and a minimal Next.js app. Run build and Playwright smoke tests. Do not deploy without separate publication approval.

Use image generation only when actually available. Otherwise create original SVG/CSS assets or a detailed art direction brief. Do not hotlink unlicensed images.