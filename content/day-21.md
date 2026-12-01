---
title: OpenShift AI's quiet corners
tags: red hat ai, openshift ai, trustyai
---

Beyond notebooks and pipelines, OpenShift AI ships two components
people walk straight past: the model registry and TrustyAI.

## Try it

- The **model registry** gives models a lifecycle — draft, staged,
  deployed — with an API and UI, so "which model is in production"
  stops being a Slack question.
- **TrustyAI**, enabled per data science cluster, watches served
  models for drift and fairness metrics, and explains *individual*
  predictions.

```
oc get modelregistry
oc get trustyaiservice -A
```

## Why it matters

MLOps fails on bookkeeping, not on math. A registry makes deployment
auditable; TrustyAI makes model behavior inspectable — drift
dashboards, per-prediction explanations — inside the same platform
that runs the workloads. No spreadsheets, no trust fall.
