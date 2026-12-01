---
title: Cockpit, your server in a browser
tags: cockpit, rhel, web console
---

Cockpit ships with RHEL and gives you a browser console for storage,
networking, services, logs, and virtual machines — no agent to
install, no license to buy.

## Try it

```
sudo dnf install cockpit
sudo systemctl enable --now cockpit.socket
```

Then open `https://your-server:9090` and log in with any system user.

## Why it matters

Cockpit is a systemd front end, not a parallel universe: every click
maps to `systemctl` or `journalctl`, so the GUI and your CLI habits
stay in sync. It even has a built-in terminal, so you never have to
choose between the two worlds.
