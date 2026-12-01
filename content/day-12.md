---
title: Ansible rolling updates with serial
tags: ansible, patterns
---

By default Ansible runs each task on every host before moving on. A
one-word `serial:` turns the same playbook into a rolling update.

## Try it

```
- hosts: webservers
  serial: 2            # or "25%", or a list: [2, "100%"]
  tasks:
    - name: rolling restart
      ansible.builtin.service:
        name: httpd
        state: restarted
```

## Why it matters

`serial` bounds your blast radius: a broken playbook stops after the
first batch instead of taking the whole fleet down. Combine it with
`any_errors_fatal: true` for a canary pattern, and use `throttle: 1`
to serialize one task — like restarts that must not overlap — inside
an otherwise parallel run.
