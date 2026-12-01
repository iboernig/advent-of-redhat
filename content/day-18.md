---
title: Read the events, then explain
tags: openshift, debugging, oc
---

When a pod misbehaves, two commands do most of the diagnosis — and one
of them is self-documenting.

## Try it

```
# events sorted by recency, not by object name
oc get events --sort-by=.lastTimestamp

# ask the API itself what a field means
oc explain pod.spec.containers.livenessProbe
oc explain deployment --recursive | less
```

## Why it matters

Events carry the *why* that `oc get` hides: failed image pulls, failed
probes, scheduler pressure. Sorting by time instead of name turns them
into a story. And `oc explain --recursive` prints a field's entire
subtree — it is the man page for the cluster's API, available offline
of any docs site.
