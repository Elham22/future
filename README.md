# SCION Project Ideas

Open BSc, MSc, PhD, semester and paper projects on SCION, offered by the
[Network Security Group](https://netsec.ethz.ch) at ETH Zurich.

**The site:** <https://netsec-ethz.github.io/future>

Every idea is one Markdown file in [`_ideas/`](_ideas/). Adding one is a pull
request that touches a single new file, so there is nothing to merge-conflict
over. The site rebuilds itself when the pull request lands.

---

## For students

Browse the [site](https://netsec-ethz.github.io/future), filter by level, and
write to the supervisor named on the idea you like. Mention the page so they
know which one you mean. Most topics can be scoped up or down -- if the subject
fits but the level does not, say so.

## For supervisors

Either way takes a few minutes:

- **Pull request** -- copy [`.github/idea-template.md`](.github/idea-template.md)
  to `_ideas/your-topic.md`, fill it in, open a PR. CI checks the front matter.
- **Issue** -- open a [new issue](../../issues/new/choose) with the
  *Propose a project idea* form and a maintainer files it for you.

To mark an idea taken, change `status` and add `student`. See
[CONTRIBUTING.md](CONTRIBUTING.md) for the full field reference.

---

## First-time setup

This repo is a plain Jekyll site. The address comes from the repository name:
`netsec-ethz/future` is served at `https://netsec-ethz.github.io/future`. To
bring it up:

1. **Create the repository** as `future` under the `netsec-ethz` organisation,
   public, and push this tree to `main`.
2. **Settings → Pages → Build and deployment → Source: GitHub Actions.**
   Do not pick "Deploy from a branch" -- `pages.yml` refuses to publish ideas
   that fail validation, and the branch source would skip that.
3. **Edit [`.github/CODEOWNERS`](.github/CODEOWNERS)** -- it currently points at
   a team that may not exist. Put a real team or a list of usernames there.
4. **Settings → Branches → protect `main`:** require a pull request, a Code
   Owners review, and the `validate` status check.
5. Push to `main`. The `pages` workflow runs and the site is live in about a
   minute.

If you later want `future.scion.org` or similar, add a `CNAME` file with the
hostname, point a DNS `CNAME` record at `netsec-ethz.github.io`, and set
`url`/`baseurl` in `_config.yml` accordingly. Nothing else changes.

> **Changing the repository name changes the URL.** `baseurl` in `_config.yml`
> must match the repository name, or every link and stylesheet 404s on the live
> site while still working locally.

## Running it locally

```sh
bundle install
bundle exec jekyll serve      # http://localhost:4000/future/
python3 scripts/validate_ideas.py
```

Commit `Gemfile.lock` after the first `bundle install` so CI builds against the
same gem versions you do.

## What is in here

```
_ideas/                  one Markdown file per project idea  <- the content
_layouts/                page templates (index card + idea page)
assets/css/style.css     the whole stylesheet, no build step
index.html               the filterable list
_config.yml              levels, statuses, groups, site metadata
scripts/validate_ideas.py   front-matter checks, run by CI on every PR
scripts/find_stale.py       lists open ideas nobody has confirmed in a year
.github/workflows/          validate, pages, stale-ideas
.github/idea-template.md    copy this to add an idea
```

## Maintenance

The one failure mode for a repo like this is accumulation: ideas that were taken
years ago, or whose supervisor has left, sitting on the front page looking open.
Two things guard against it.

- Every idea carries `last_reviewed`. Bumping it is the act of saying "yes, still
  on offer".
- `stale-ideas.yml` runs monthly and opens a single issue listing every open idea
  not confirmed within `stale_after_months` (12 by default, set in `_config.yml`).
  Working through that checklist once a year is the entire maintenance burden.

## Scope

Currently NetSec only. The `group` field on each idea and the `groups` list in
`_config.yml` are there so the repo can be opened to other SCION institutions
later -- adding one is a single config entry, and existing files do not change.

## Note on the examples

The four files in `_ideas/` are illustrative, with placeholder supervisors and
email addresses. Delete them once you have real entries, or keep one as a
worked reference.
