---
title: "eBPF offload for the SCION border router data plane"
summary: "Move the hot path of the border router into eBPF/XDP and measure what the kernel bypass is actually worth on commodity hardware."
levels: [msc]
status: taken
group: netsec
supervisors:
  - name: "Example Supervisor"
    email: "example@inf.ethz.ch"
tags: [data-plane, ebpf, performance, border-router]
added: 2026-03-14
last_reviewed: 2026-11-15
student: "Example Student"
---

## Context

The reference border router forwards in userspace, which is convenient for
development and leaves throughput on the table. An XDP implementation of the
forwarding path -- hop field verification, path advancement, interface lookup --
would show how much of the gap is the architecture and how much is the
implementation.

## What you would do

- Implement the forwarding hot path as an XDP program, falling back to userspace
  for anything it cannot handle.
- Verify correctness against the reference implementation.
- Benchmark on commodity NICs and report where the remaining cost sits.

## What you need

C, kernel-adjacent experience, and patience with the eBPF verifier.

## Scope

Taken. Listed here because the follow-up questions -- hardware offload, and the
same treatment for the SCION-IP gateway -- are still open; write to the supervisor
if that direction interests you.
