---
title: A supply-chain carol
tags: hardened images, lightwell, supply chain
---

The final door ties the calendar together. [Red Hat Hardened Images](https://images.redhat.com)
secure the *foundation*: distroless, SLSA L3, aiming at zero CVEs in
the runtime. [Lightwell](https://www.redhat.com/en/lightwell), the
Red Hat and IBM initiative, secures what you stack on top: patched,
signed builds of the open source components you actually depend on,
maintained far beyond traditional product lifecycles.

## Try it

Lightwell publishes its advisories to OSV, so you can ask the
vulnerability database directly:

```
curl -s -X POST https://api.osv.dev/v1/query \
  -H 'Content-Type: application/json' \
  -d '{"package": {"name": "h11", "ecosystem": "Red Hat Lightwell"}}' \
  | python3 -m json.tool | head -20
```

Every hit is an `RHLW-*` advisory with a `+rhlw.1` build that carries
the fix. And pull the foundation that needs no patching tonight:

```
podman pull registry.access.redhat.com/hi/python:3.14
```

## Why it matters

Hardened images shrink the attack surface down to "just your app";
Lightwell covers the gap upstream abandons — end-of-life and
slow-to-patch components, delivered as signed artifacts with SBOMs
and their own security advisories. This calendar's own container is
the extreme case: built on a hardened image, it has zero third-party
Python dependencies. The most secure dependency is the one you never
add — and for everything else, there is Lightwell. Sleep well tonight.
