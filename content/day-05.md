---
title: systemd timers beat cron
tags: systemd, scheduling
---

Cron is fine, but systemd timers add logging, dependencies, randomized
delays, and `Persistent=` — missed runs catch up after the next boot.

## Try it

```
systemctl list-timers --all
systemctl cat logrotate.timer
```

Your own timer is two small units, for example
`~/.config/systemd/user/backup.timer`:

```
[Timer]
OnCalendar=*-*-* 03:00:00
Persistent=true

[Install]
WantedBy=timers.target
```

Enable it with `systemctl --user enable --now backup.timer`.

## Why it matters

`Persistent=true` means a laptop that slept through 3 a.m. still runs
the job when it wakes. Every execution lands in the journal
(`journalctl -u backup.service`), and `RandomizedDelaySec=` spreads
load instead of every job thundering at exactly midnight.
