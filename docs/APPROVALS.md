# Approval protocol

Required gates: opportunity, product_strategy, outline, manuscript, brand_identity, offer, landing_page and final_delivery.

States: pending, approved, changes_requested, rejected, superseded. A gate applies to the artifact version reviewed; changes to that artifact invalidate its approval.

Record decisions with:
```bash
python3 scripts/infogenesis.py approve --project projects/my-product --gate opportunity --decision approved --note "Audience and problem approved"
```

Approval of a sales page is not approval to deploy it. Publishing, deployment and live checkout/payment configuration require separate, action-specific approval.
