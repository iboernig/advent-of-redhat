---
title: Granite anywhere, vLLM underneath
tags: red hat ai, inference, granite
---

Red Hat's AI Inference Server packages vLLM as a supported product
that runs wherever a container runs — laptop, VM, OpenShift, edge —
and the Granite model family is Apache-2.0 on
[Hugging Face](https://huggingface.co/ibm-granite).

## Try it

Serve a small Granite model yourself with vLLM's OpenAI-compatible
server:

```
podman run --rm -p 8000:8000 \
  -v ~/.cache/huggingface:/root/.cache/huggingface \
  docker.io/vllm/vllm-openai:latest \
  --model ibm-granite/granite-3.3-2b-instruct
```

```
curl http://localhost:8000/v1/models
```

## Why it matters

The API is OpenAI-compatible, so the same client code works against a
laptop model at night and a scaled deployment at work. Small Granite
models run on plain CPUs, which moves prototyping out of the queue for
the GPU cluster and onto your desk.
