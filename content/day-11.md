---
title: oc rsync and port-forward
tags: openshift, development, oc
---

You do not need to expose anything to the internet to work against a
cluster: `oc port-forward` brings a pod's port to your laptop, and
`oc rsync` syncs directories in and out of running pods.

## Try it

```
# Local port 5432 to the database pod
oc port-forward pod/postgres-1 5432:5432

# Push code into a running pod, live
oc rsync ./src my-pod:/opt/app/src --no-perms --delete
```

## Why it matters

Developers burn hours recreating cluster services locally, or worse,
exposing them with public routes. Port-forwarding is instant,
encrypted through the API server, and requires zero cluster
privileges. `oc rsync` plus your editor's file-watch is the poor man's
hot reload — against the *real* cluster.
