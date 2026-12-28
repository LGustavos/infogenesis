# Approval protocol

Required gates: opportunity, product_strategy, outline, manuscript, brand_identity, offer, landing_page, marketing_plan and publication.

States: pending, approved, changes_requested, rejected, superseded. A gate applies to the artifact version reviewed; changes to that artifact invalidate its approval.

Record decisions with:
```bash
python3 scripts/infogenesis.py approve --project projects/my-product --gate opportunity --decision approved --note "Audience and problem approved"
```

Approval for a marketing plan is not approval to spend. Approval for a landing page is not approval to deploy. Ask separately with target, cost, content and timing.