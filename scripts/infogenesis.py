#!/usr/bin/env python3
"""Local-first InfoGenesis product and sales-page project CLI."""
from __future__ import annotations
import argparse
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

GATES = ["opportunity", "product_strategy", "outline", "manuscript", "brand_identity", "offer", "landing_page", "final_delivery"]
FOLDERS = ["00-briefing", "01-research", "02-strategy", "03-content", "04-utilities", "05-brand", "06-deliverables", "07-offer", "08-landing-page", "09-approvals", "10-final-report"]

def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "novo-produto"

def init(args):
    slug = args.slug or slugify(args.name)
    base = (Path(args.output).expanduser() / slug).resolve()
    if base.exists() and any(base.iterdir()):
        print(f"Directory is not empty: {base}", file=sys.stderr)
        return 2
    for folder in FOLDERS:
        (base / folder).mkdir(parents=True, exist_ok=True)
    approvals = "".join(f"  {g}:\n    status: pending\n    artifact: null\n    note: null\n" for g in GATES)
    name = args.name.replace('"', "'")
    project = (
        f'project:\n  id: "{slug}"\n  name: "{name}"\n  status: briefing\n  version: 1\n'
        f'  product:\n    category: {args.type}\n  workflow:\n    active: {args.workflow}\n    current_stage: briefing\n'
        f'  approvals:\n' + "".join(f"    {g}: pending\n" for g in GATES) +
        "  constraints:\n    budget: null\n    target_price: null\n    sales_page_cta: null\n    publication_authorized: false\n"
    )
    (base / "project.yaml").write_text(project, encoding="utf-8")
    (base / "PROJECT.md").write_text(f"# {args.name}\n\n## Goal\nDescribe the customer outcome.\n\n## Audience\nTo be researched and approved.\n\n## Product format\nTo be defined.\n\n## Sales page CTA\nTo be supplied or explicitly left as a placeholder.\n\n## Constraints\nBudget, time, format and exclusions.\n", encoding="utf-8")
    (base / "00-briefing/briefing.md").write_text("# Briefing\n\n- Idea:\n- Audience:\n- Expertise/context:\n- Product format:\n- Budget and time:\n- Sales page CTA/destination:\n- Constraints/exclusions:\n", encoding="utf-8")
    (base / "09-approvals/decisions.yaml").write_text("approvals:\n" + approvals, encoding="utf-8")
    (base / "09-approvals/approval-log.md").write_text("# Approval log\n\nNo approvals recorded.\n", encoding="utf-8")
    (base / "10-final-report/delivery-report.md").write_text("# Delivery report\n\nStatus: in progress\n", encoding="utf-8")
    print(base)
    return 0

def read_states(path):
    states, current = {}, None
    if not path.exists():
        return states
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^  ([a-z_]+):\\s*$", line)
        if m:
            current = m.group(1)
        m = re.match(r"^    status:\\s*([a-z_]+)", line)
        if m and current:
            states[current] = m.group(1)
    return states

def status(args):
    p = Path(args.project).expanduser().resolve()
    if not p.exists():
        print(f"Project not found: {p}", file=sys.stderr)
        return 2
    states = read_states(p / "09-approvals/decisions.yaml")
    print(f"Project: {p.name}\nPath: {p}\nApprovals:")
    for gate in GATES:
        print(f"  [{'x' if states.get(gate) == 'approved' else ' '}] {gate}: {states.get(gate, 'missing')}")
    print("Folders:")
    for folder in FOLDERS:
        print(f"  [{'x' if (p / folder).exists() else ' '}] {folder}")
    return 0

def approve(args):
    p = Path(args.project).expanduser().resolve()
    if not p.exists():
        print(f"Project not found: {p}", file=sys.stderr)
        return 2
    path = p / "09-approvals/decisions.yaml"
    if not path.exists():
        print("Missing decisions.yaml", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"(?ms)^  {re.escape(args.gate)}:\\n.*?(?=^  [a-z_]+:\\n|\\Z)")
    note = args.note.replace('"', "'")
    block = f"  {args.gate}:\n    status: {args.decision}\n    artifact: {args.artifact or 'null'}\n    note: \"{note}\"\n"
    if pattern.search(text):
        text = pattern.sub(block, text, count=1)
    else:
        text += block
    path.write_text(text, encoding="utf-8")
    with (p / "09-approvals/approval-log.md").open("a", encoding="utf-8") as log:
        log.write(f"\n## {args.gate} — {args.decision}\n\n- Date: {datetime.now(timezone.utc).isoformat()}\n- Artifact: {args.artifact or 'not specified'}\n- Note: {args.note}\n")
    print(f"Recorded {args.decision} for {args.gate}.")
    return 0

def validate(args):
    p = Path(args.project).expanduser().resolve()
    if not p.exists():
        print(f"Project not found: {p}", file=sys.stderr)
        return 2
    required = ["project.yaml", "PROJECT.md", "00-briefing/briefing.md", "09-approvals/decisions.yaml", "09-approvals/approval-log.md"]
    missing = [f for f in required if not (p / f).is_file()]
    empty = [str(f.relative_to(p)) for f in p.rglob("*") if f.is_file() and f.stat().st_size == 0]
    print(f"Validation: {p}\nRequired files: {len(required) - len(missing)}/{len(required)}\nEmpty files: {len(empty)}")
    if missing:
        print("Missing: " + ", ".join(missing))
    if empty:
        print("Empty: " + ", ".join(empty))
    return 1 if missing or empty else 0

def main():
    parser = argparse.ArgumentParser(description="InfoGenesis digital product and sales-page tools")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("init")
    p.add_argument("--name", required=True); p.add_argument("--slug"); p.add_argument("--type", choices=["educational", "utility", "hybrid"], default="hybrid")
    p.add_argument("--workflow", choices=["full-product", "product-only", "landing-only"], default="full-product"); p.add_argument("--output", default="projects"); p.set_defaults(func=init)
    p = sub.add_parser("status"); p.add_argument("--project", required=True); p.set_defaults(func=status)
    p = sub.add_parser("approve"); p.add_argument("--project", required=True); p.add_argument("--gate", required=True, choices=GATES)
    p.add_argument("--decision", required=True, choices=["approved", "changes_requested", "rejected", "superseded"]); p.add_argument("--note", default=""); p.add_argument("--artifact"); p.set_defaults(func=approve)
    p = sub.add_parser("validate"); p.add_argument("--project", required=True); p.set_defaults(func=validate)
    args = parser.parse_args()
    return args.func(args)

if __name__ == "__main__":
    raise SystemExit(main())
