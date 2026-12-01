---
title: SELinux denials are clues, not bugs
tags: selinux, security
---

When something fails on RHEL with "Permission denied" but the classic
Unix permissions look fine, SELinux is usually trying to tell you
something.

## Try it

```
getenforce                         # Enforcing / Permissive
ausearch -m avc -ts recent         # what was denied, and why
```

The two most common fixes — neither of which is `setenforce 0`:

```
# Restore the right label on a moved file
restorecon -Rv /var/www/html

# Allow a service on a non-standard port
semanage port -a -t http_port_t -p tcp 8081
```

## Why it matters

SELinux confines services even when the service itself is
compromised. Disabling it to "fix" an app trades a five-minute label
fix for removing a whole layer of defense. Install
`setroubleshoot-server` and let `sealert` explain the denial in plain
language.
