---
title: image mode for RHEL
tags: rhel, bootc, rpm-ostree
---

RHEL can now be built like a container image: declare the OS in a
Containerfile with `bootc`, and every update becomes an atomic,
bootable, rollback-able image.

## Try it

On an image-mode system:

```
rpm-ostree status
rpm-ostree install htop        # layered, like a package
rpm-ostree rollback            # boot the previous image next time
systemctl reboot
```

## Why it matters

`rpm-ostree rollback` makes updates reversible by design — the
previous deployment stays in the boot menu. And because the OS is an
OCI image, the same build, test, and ship pipeline that works for your
apps works for the OS itself. Golden images stop being snowflakes you
hand-patch and start being commits you can diff.
