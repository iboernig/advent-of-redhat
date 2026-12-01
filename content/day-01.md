---
title: Rootless containers with Podman
tags: podman, containers
---

No daemon, no root, no problem — Podman gives you OCI containers that
run as *your* user.

## Try it

```
podman run -d --name web -p 8080:80 docker.io/library/nginx
podman ps
```

Make it survive reboots with a Quadlet unit instead of `--restart`:

```
mkdir -p ~/.config/containers/systemd
cat > ~/.config/containers/systemd/web.container <<'EOF'
[Container]
Image=docker.io/library/nginx
PublishPort=8080:80
EOF
systemctl --user daemon-reload
systemctl --user start web.service
```

## Why it matters

Rootless Podman maps your UID into the container through user
namespaces, so a compromised container starts with far less to grab.
Quadlet files are plain systemd units — logs, dependencies, and
`journalctl` all work the way you already know.
