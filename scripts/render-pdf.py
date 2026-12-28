#!/usr/bin/env python3
"""Render a local HTML file to PDF using Playwright Python."""
import argparse
from pathlib import Path
import sys

def main():
    parser = argparse.ArgumentParser(description="Render HTML to PDF with Playwright")
    parser.add_argument("--html", required=True, help="Path to an HTML file")
    parser.add_argument("--output", required=True, help="Destination PDF path")
    parser.add_argument("--format", default="A4", choices=["A4", "Letter"])
    args = parser.parse_args()
    source = Path(args.html).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    if not source.is_file():
        print(f"HTML file not found: {source}", file=sys.stderr)
        return 2
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright is not installed. Run: python -m pip install playwright && python -m playwright install chromium", file=sys.stderr)
        return 2
    output.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(source.as_uri(), wait_until="networkidle")
        page.pdf(path=str(output), format=args.format, print_background=True, prefer_css_page_size=True)
        browser.close()
    if not output.is_file() or output.stat().st_size == 0:
        print("PDF output was not created correctly.", file=sys.stderr)
        return 1
    print(f"PDF created: {output} ({output.stat().st_size} bytes)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
