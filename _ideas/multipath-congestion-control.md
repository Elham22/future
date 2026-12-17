---
title: "Multipath congestion control for SCION end hosts"
summary: "Design and evaluate a congestion controller that treats SCION's multiple disjoint paths as one transport, and measure what it buys over single-path QUIC."
levels: [msc, semester]
status: open
group: netsec
supervisors:
  - name: "Example Supervisor"
    email: "example@inf.ethz.ch"
tags: [data-plane, transport, congestion-control, quic]
added: 2026-11-03
last_reviewed: 2026-11-03
links:
  - title: "SCION: A Secure Internet Architecture"
    url: "https://scion-architecture.net/"
---

## Context

An end host in SCION picks its own paths, and usually has several that are
genuinely disjoint rather than nominally so. Standard congestion control was not
written with that in mind: run one connection per path and the flows compete with
each other as readily as with anyone else, and the aggregate behaves unfairly at
shared bottlenecks.

Multipath TCP has well-studied answers to this, but they assume a path set that is
discovered and fairly static. In SCION the path set is explicit, known in advance,
and can be reshuffled at any time, which changes what a controller can reasonably
assume.

## What you would do

- Reproduce the problem on a small testbed: several disjoint SCION paths, one
  shared bottleneck, and a measurement of how badly naive per-path control behaves.
- Implement a coupled controller in a SCION-enabled QUIC stack.
- Evaluate against single-path QUIC and against uncoupled multipath, on both
  synthetic topologies and the production SCION network.

## What you need

Comfortable with Go or Rust, and with reading a transport stack rather than only
using one. A networking course covering congestion control. Prior QUIC experience
is useful but not required.

## Scope

A semester project would take an existing coupled algorithm and port it, with
evaluation limited to the testbed. An MSc thesis is expected to adapt the
algorithm to SCION's explicit path set and to evaluate on the production network.
