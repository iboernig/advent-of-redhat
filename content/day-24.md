---
title: Teach a model something new
tags: red hat ai, instructlab, rhel ai
---

The Christmas miracle door: with RHEL AI (or upstream InstructLab),
you improve a model by *teaching* it — a taxonomy of skills, a handful
of question-answer examples, and synthetic data generation does the
rest.

## Try it

```
ilab init

# describe your skill in the taxonomy tree
vim taxonomy/knowledge/my-area/my-topic/qna.yaml

# generate synthetic training data, then tune
ilab data generate
ilab model train
ilab model chat
```

## Why it matters

You are not fine-tuning on a giant corpus — you seed a small, labeled
skill and let a teacher model expand it into a training set. That
loop — taxonomy, synthetic data, tuned model, chat to verify — is the
whole idea behind RHEL AI, and it runs on a single machine. Teaching a
machine something new for the holidays: what could be more in the
spirit of the season?
