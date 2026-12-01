---
title: oc adm must-gather
tags: openshift, debugging, support
---

When a cluster misbehaves, one command collects the relevant state
from every layer — API objects, operators, logs, networking — into a
tarball that support engineers actually want.

## Try it

```
oc adm must-gather
```

Only care about one operator? Its documentation names a collector
image:

```
oc adm must-gather --image=<operator-must-gather-image>
```

## Why it matters

must-gather images are pluggable — operators ship collectors that know
what their own diagnostics mean. Collecting `oc get clusteroperators`
by hand is slower and loses exactly the context you will miss later.
Rule of thumb from every support engineer ever: run it *while* the
problem is happening, not after.
