# Contributing

Thanks for adding to the list. There are two routes, and the second one does not
require Git.

## Route 1 — pull request

```sh
git clone https://github.com/netsec-ethz/future.git
cd future
cp .github/idea-template.md _ideas/my-topic.md
$EDITOR _ideas/my-topic.md
python3 scripts/validate_ideas.py      # needs: pip install pyyaml
```

Then open a pull request. One idea per file, one file per pull request where you
can. CI runs the same validator and a Jekyll build; a maintainer reviews the
content, not the mechanics.

The file name becomes the URL, so keep it short and lowercase:
`_ideas/path-diversity.md` → `/future/ideas/path-diversity/`.

## Route 2 — issue form

Open a [new issue](../../issues/new/choose), pick *Propose a project idea*, and
fill in the form. A maintainer turns it into a file. Use the same route to
report that an idea has been taken, finished, or should come down.

---

## Field reference

Everything lives in the YAML front matter at the top of the file.

| Field | Required | Notes |
|---|---|---|
| `title` | yes | Short and concrete. Shown as the page heading. |
| `summary` | yes | One or two sentences for the index page. Under 45 words; the validator enforces it. |
| `levels` | yes | A **list**. Any of `bsc`, `msc`, `phd`, `semester`, `paper`. Several is normal. |
| `status` | yes | `open`, `taken` or `completed`. |
| `group` | yes | `netsec` for now. See `groups` in `_config.yml`. |
| `supervisors` | yes | List of `- name:` with an optional `email:`. At least one. |
| `added` | yes | `YYYY-MM-DD`. Set once, never changed. |
| `last_reviewed` | yes | `YYYY-MM-DD`. Bump whenever you confirm the idea is still on offer. |
| `tags` | no | Lowercase keywords, hyphenated. Feeds the site search box. |
| `student` | when taken | Required once `status` is `taken` or `completed`. |
| `links` | no | List of `- title:` / `url:` for background reading. |

A minimal, valid file:

```yaml
---
title: "Measuring path diversity in the production SCION network"
summary: "Build a long-running measurement of how many disjoint paths real
  SCION hosts have, and how that changes over weeks."
levels: [bsc, semester]
status: open
group: netsec
supervisors:
  - name: "Jane Doe"
    email: "jane.doe@inf.ethz.ch"
tags: [measurement, control-plane]
added: 2026-12-17
last_reviewed: 2026-12-17
---

## Context
...
```

### Writing the body

Four headings, in this order, keep the pages comparable:

- **Context** — why this matters and what already exists.
- **What you would do** — concrete milestones, starting with something a student
  can begin in week one.
- **What you need** — prerequisites, honestly stated.
- **Scope** — what changes between levels, if the idea spans more than one.

Write for a student who has not taken your course. The most common failure is a
description that only makes sense to someone already inside the project.

## Updating an idea

- **Taken:** set `status: taken`, add `student:`, bump `last_reviewed`.
- **Still open a year on:** bump `last_reviewed`. That is the whole ritual, and
  it is what keeps the front page honest.
- **No longer on offer:** delete the file. Git keeps the history.

## Adding a level, status or group

Add an entry to the relevant list in `_config.yml`. The filter bar, the idea
pages and the validator all read from there, so nothing else needs changing.

## Review

Pull requests need a Code Owners review. Maintainers look at whether the idea is
real, scoped sensibly, and understandable to an outsider — the front matter is
CI's problem, not theirs.
