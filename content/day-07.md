---
title: firewalld zones and rich rules
tags: firewalld, security, rhel
---

Firewalld is not iptables with extra steps — zones let services move
between trust levels, and rich rules express things plain service
entries cannot.

## Try it

```
firewall-cmd --get-active-zones
firewall-cmd --zone=internal --add-service=https --permanent
firewall-cmd --reload
```

A rich rule — allow SSH from one subnet only:

```
firewall-cmd --add-rich-rule='rule family=ipv4 source address=10.0.0.0/24 service name=ssh accept' --permanent
```

## Why it matters

Your laptop moves: cafe, office, home. Zones change with it —
`firewall-cmd --zone=home --change-interface=wlan0` — without touching
the rules themselves. And unlike `iptables-save`, every change is
explicitly runtime or `--permanent`, so you can test a rule before you
commit to it.
