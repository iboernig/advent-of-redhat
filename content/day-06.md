---
title: nmcli, networking without the TUI
tags: networkmanager, nmcli, rhel
---

Everything NetworkManager does — bonds, VLANs, Wi-Fi, routes — is
scriptable through `nmcli`, and it is already on every RHEL box.

## Try it

```
nmcli device status
nmcli connection add type ethernet con-name lab ifname eth0 \
  ipv4.method manual ipv4.addresses 192.168.1.10/24 ipv4.gateway 192.168.1.1
nmcli connection up lab
```

Wi-Fi from the shell:

```
nmcli device wifi list
nmcli device wifi connect SSID password 'secret'
```

## Why it matters

`nmcli connection modify` edits the *profile*, not the runtime state,
so changes survive reboots — the difference between "works now" and
"works after the next restart". It makes headless servers and lab
machines configurable over SSH with no editor and no nmtui dance.
