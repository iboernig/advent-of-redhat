---
title: Source-to-Image, build without a Containerfile
tags: openshift, builds, s2i
---

`oc new-app` with the `language~repo` syntax builds straight from
source — OpenShift pulls the repository, runs the language's S2I
builder image, and produces a running application. No Containerfile
anywhere.

## Try it

```
oc new-app python~https://github.com/sclorg/django-ex --name=demo
oc logs -f bc/demo
oc expose service/demo
```

## Why it matters

S2I builds are layered reproducibly: source on top, runtime below, and
the same build runs in CI or on a cluster. Patching the runtime means
picking a new builder image, not editing a Containerfile — and every
build logs its exact commits. It is the fastest honest path from
`git push` to a route on a cluster.
