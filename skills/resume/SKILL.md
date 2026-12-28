---
name: resume
description: Resume an interrupted project from persisted files and approval records.
disable-model-invocation: true
---

Read project.yaml, PROJECT.md, decisions.yaml and artifact files. Reconcile status with actual files. Avoid repeating completed work. Continue from earliest unblocked stage and stop at next approval gate.