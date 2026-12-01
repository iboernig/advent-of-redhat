---
title: Ansible ad-hoc commands
tags: ansible, automation
---

You do not need a playbook to automate one thing across every host.

## Try it

```
ansible all -i inventory -m setup -a "filter=ansible_fqdn"
ansible all -i inventory -m dnf -a "name=git state=present" --become
ansible webservers -i inventory -m service -a "name=httpd state=restarted"
```

## Why it matters

Anything you find yourself SSH-ing into five hosts to do by hand is a
candidate for one ad-hoc command first, a playbook later. Add
`--check` for a dry run, and `--become` when the task needs root.
