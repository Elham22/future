---
title: "Measuring path diversity in the production SCION network"
summary: "Build a long-running measurement of how many genuinely disjoint paths real SCION hosts have, and how that changes over weeks and across ISDs."
levels: [bsc, semester]
status: open
group: netsec
supervisors:
  - name: "Example Supervisor"
    email: "example@inf.ethz.ch"
tags: [measurement, control-plane, data-analysis]
added: 2026-09-20
last_reviewed: 2026-12-01
---

## Context

Path diversity is the premise behind most of SCION's availability and multipath
arguments, but the numbers usually quoted come from topology snapshots rather than
from what hosts actually see over time. How many usable, disjoint paths a host has
in practice, how stable that set is, and how much it varies between ISDs are open
questions with a fairly direct measurement answer.

## What you would do

- Write a collector that periodically fetches and stores the path sets available
  from a handful of vantage points.
- Define disjointness carefully: link, AS, and ISD level all give different
  answers, and the differences are the interesting part.
- Run the collection for several weeks and analyse churn, diversity, and
  correlation with known topology changes.
- Publish the dataset and the plots.

## What you need

Python and a willingness to be careful with data. No prior SCION knowledge needed
-- the first two weeks are a guided introduction.

## Scope

As a BSc thesis this is the full pipeline plus the written analysis. As a semester
project, the collector and a first month of data would be enough.
