---
title: Canary routes without a service mesh
tags: openshift, networking, routes
---

An OpenShift route can split traffic between backends by weight —
canary releases with zero extra infrastructure.

## Try it

```
oc set route-backends www v1=90 v2=10
oc describe route www
```

Shift it live as confidence grows, or pull it back in seconds:

```
oc set route-backends www v1=100 v2=0
```

## Why it matters

The HAProxy-backed routers you already run speak weights; the route
object just exposes them. For "send 10% of real traffic to the new
version and watch the error rate", you need no service mesh, no extra
hop, and no new CRD to babysit — the router is already in the budget.
