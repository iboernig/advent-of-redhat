---
title: oc debug, shell into anything
tags: openshift, oc, debugging
---

`oc debug` starts an ephemeral pod — and can even launch one in a
node's host namespaces. It is the OpenShift way to answer "what does
this thing see right now?"

## Try it

```
# Root shell on a node, via a privileged pod
oc debug node/worker-01

# Debug container inside a running pod's namespaces
oc debug pod/my-pod --target=main
```

And for a Deployment that crash-loops before you can ever `exec` in:

```
oc debug deploy/my-app
```

## Why it matters

`oc debug deploy/` copies the pod spec and drops the crashed entrypoint
in favor of a shell — you get the exact image, mounts, and environment
of the broken pod with none of the crashing. `oc debug node/` reads the
host's container runtime and filesystem directly, which makes it the
tool of last resort before any support case.
