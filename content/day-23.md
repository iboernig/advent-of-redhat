---
title: OpenShift Virtualization
tags: openshift, virtualization, cnv
---

OpenShift Virtualization runs KVM virtual machines as first-class
workloads — a `VirtualMachine` object, scheduled and managed like any
pod.

## Try it

```
virtctl console my-vm       # like virsh console, but for the cluster
oc get vmi -w               # watch VM instances come up
oc describe vm my-vm
```

Import existing disk images straight from a URL, and hotplug volumes
when a guest needs more space.

## Why it matters

Lift-and-shift does not have to mean "two platforms forever". VMs get
routes, services, NetworkPolicies, and monitoring like everything
else, so the database VM and the containers next to it share one
operational model. Your existing qcow2 disks come along for the ride.
