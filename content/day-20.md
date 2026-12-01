---
title: Make Ansible faster tonight
tags: ansible, performance
---

Three config lines routinely halve playbook run times — and one hidden
command shows you what is actually set.

## Try it

```
# what differs from the defaults?
ansible-config dump --only-changed
```

Then in `ansible.cfg`:

```
[defaults]
forks = 25
gathering = smart
fact_caching = jsonfile
fact_caching_connection = ~/.cache/ansible

[ssh_connection]
pipelining = True
```

## Why it matters

Pipelining removes the temp-file-and-scp round trip for every module
execution — often the single biggest win. `forks` defaults to 5, which
is timid for anything bigger than a laptop. Fact caching stops you
from re-gathering the same facts play after play, and `smart`
gathering skips the whole step when the cache is fresh.
