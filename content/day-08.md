---
title: journalctl beyond the basics
tags: systemd, journalctl, debugging
---

The journal indexes far more than people use: priority, boot, unit,
and full-text search with regular expressions.

## Try it

```
journalctl -p err -b                # errors from this boot
journalctl -u httpd -f              # follow one unit
journalctl --grep='timed? out'      # regex across everything
journalctl -k -b -1                 # kernel messages, previous boot
journalctl --disk-usage
```

## Why it matters

`--grep` runs against the indexed journal, not a linear scan, so
searching months of logs is fast. `-b -1` turns a "it broke last
night" mystery into a two-second query — and a persistent journal
across reboots is one config line away (`Storage=persistent` in
`/etc/systemd/journald.conf`).
