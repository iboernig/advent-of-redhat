---
title: Ansible filter gems
tags: ansible, jinja, filters
---

Half of Ansible's power lives in filters nobody reads about. Four that
pay for themselves immediately:

## Try it

```
{{ defaults | combine(overrides) }}      # merge dicts, keep keys
{{ config | dict2items }}                # dict -> [{key, value}]
{{ [1, 2] | zip(['a', 'b']) | list }}    # pair two lists
{{ users | subelements('ssh_keys') }}    # nested loops over data
```

The classic `subelements` payoff — one task, every user, every key:

```
- name: authorized keys for every user
  ansible.posix.authorized_key:
    user: "{{ item.0.name }}"
    key: "{{ item.1 }}"
  loop: "{{ users | subelements('ssh_keys') }}"
```

## Why it matters

These turn "maintain a parallel list for every relationship" into
"transform the one true structure" — less to keep in sync, less to get
wrong. `combine` takes `list_merge='append'` for the deep cases, and
`dict2items`/`items2dict` round-trip cleanly. Model your data this way
and the playbooks shrink.
