---
title: "Formal verification of control-plane PKI key rollover"
summary: "Model SCION's TRC update and key rollover procedure in a protocol verifier, and prove -- or break -- the properties the design assumes under partial deployment."
levels: [phd, paper]
status: open
group: netsec
supervisors:
  - name: "Example Supervisor"
    email: "example@inf.ethz.ch"
tags: [control-plane, formal-methods, pki, verification]
added: 2026-10-11
last_reviewed: 2026-10-11
---

## Context

The trust root configuration is the anchor of SCION's control-plane PKI, and
updating it is the operation where its security properties are most load-bearing
and least exercised. The procedure has been reasoned about carefully on paper. It
has not been mechanised end to end, and the interesting cases -- a partially
propagated update, a compromised voting key, a rollback attempt during a
quorum change -- are exactly the ones informal reasoning handles worst.

## What you would do

- Model the update procedure in Tamarin or ProVerif, including the quorum rules.
- State the intended properties precisely. This is most of the work, and it is
  where the contribution lies.
- Verify under a realistic attacker, including partial deployment and
  out-of-order propagation.
- Feed anything you find back into the specification.

## What you need

Experience with a protocol verifier, or strong motivation to acquire it quickly.
Background in formal methods and applied cryptography.

## Scope

Framed as a PhD topic, but a well-defined slice -- a single property, fully
mechanised -- makes a good paper project for a student with the right background.
