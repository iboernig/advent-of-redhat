---
title: Podman AI Lab
tags: red hat ai, podman, llm
---

Podman Desktop's AI Lab extension downloads open models — including
Red Hat's Granite family — and serves them locally. No GPU farm, no
cloud account, just containers doing the work.

## Try it

In Podman Desktop, open the **AI Lab** extension, download a model
(Granite is a good start), and start the inference server. It runs as
an ordinary Podman container, so everything you already know applies:

```
podman ps
curl http://localhost:<port-from-the-ai-lab-ui>/v1/models
```

## Why it matters

Local models keep prompts on your machine and work at 35,000 feet.
The AI Lab recipes are plain containers with Compose files — you can
read, modify, and reuse them like any other Podman asset, which makes
them an honest way to learn how LLM-backed applications are wired.
