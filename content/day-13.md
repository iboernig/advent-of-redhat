---
title: Handlers that listen
tags: ansible, patterns
---

Handlers usually key on notify-by-name, which couples tasks and
handlers tightly. The `listen:` key decouples them.

## Try it

```
- name: install config
  ansible.builtin.template:
    src: httpd.conf.j2
    dest: /etc/httpd/conf/httpd.conf
  notify: restart web server

handlers:
  - name: restart httpd
    listen: restart web server
  - name: clear cache
    listen: restart web server
```

Need handlers to fire *right now*, not at end of play?

```
- ansible.builtin.meta: flush_handlers
```

## Why it matters

Many tasks can notify one topic, and one topic can fan out to many
handlers — renaming a handler no longer breaks every task that
notifies it. `flush_handlers` matters when a later task depends on the
restart having already happened; it is the difference between
"eventually" and "now".
