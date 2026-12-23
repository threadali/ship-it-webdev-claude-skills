# Ship It · Claude Web Development Skills and Agents

Claude Code skills for web development that take a website or a web app from a rough idea to a safe launch. You get 25 skills and 7 agents for feature specs, API design, frontend and backend builds, code review, debugging, testing with Playwright, database design and migrations, CI pipelines, monitoring, releases, deploys and website launch checks. Install once and ask in plain words.

[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange.svg)](#install-in-60-seconds)
[![Skills 25](https://img.shields.io/badge/skills-25-brightgreen.svg)](#the-25-web-development-skills)
[![Agents 7](https://img.shields.io/badge/agents-7-brightgreen.svg)](#the-web-development-agent-team)

**Who it is for.** Freelance developers, small web studios, agencies that build client sites and founders who build with Claude Code and want the result to hold up in production.

**What you get.**

- A one page feature spec with acceptance criteria you can test, before any code is written
- A build that works after every commit, with fakes for payments, email and other outside services
- Screens with loading, empty and error states, and endpoints that check who owns each record
- A code review that ranks findings as must fix, should fix or small note, each with the way it fails
- Debugging that finds the root cause and leaves a test behind so the bug stays gone
- Playwright browser tests, a test plan by risk and proof that the app really runs before anyone says done
- Database changes with zero downtime, a release with a version and a changelog, and a deploy with the way back ready
- A CI pipeline that tests every pull request, and alerts that tell you about a fault before a customer does
- A website launch check that catches the noindex tag, the missing redirect and the form that emails nobody
- Five small Python scripts with nothing to install, and nothing pushed, deployed or deleted without your yes

## Install in 60 seconds

In Claude Code run

```
/plugin marketplace add threadali/ship-it-webdev-claude-skills
/plugin install ship-it-webdev@ship-it-webdev
```

Then just ask. "Review this pull request before I merge it", "Why does checkout fail only in production" or "Run a launch check on example.com". Claude picks the right web development skill by itself. You can also call one by name, for example `/ship-it-webdev:pull-request-review`.

Already use the [Rank Arrow marketplace](https://github.com/threadali/rankarrow-claude-skills)? Then one line is enough.

```
/plugin install ship-it-webdev@rankarrow
```

Prefer plain files? Copy the skills and agents into your Claude folder instead. This works in macOS, Linux and Git Bash on Windows.

```
git clone https://github.com/threadali/ship-it-webdev-claude-skills
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r ship-it-webdev-claude-skills/skills/* ~/.claude/skills/
cp ship-it-webdev-claude-skills/agents/*.md ~/.claude/agents/
```

<details>
<summary>Update or remove</summary>

```
/plugin marketplace update ship-it-webdev
/plugin uninstall ship-it-webdev@ship-it-webdev
```

</details>

## The 25 web development skills

The skills follow one path from plan to live, so the output of one is the input of the next.

```mermaid
flowchart LR
  A[Plan] --> B[Build]
  B --> C[Review and test]
  C --> D[Ship]
  D --> A
```

### Planning, spec, API and database design skills

| Skill | Ask it to |
|---|---|
| `feature-spec` | Turn a rough request into a one page spec with scope, user stories and acceptance criteria |
| `task-breakdown` | Cut a feature into small ordered tasks, each with its files, its check and its size |
| `architecture-decision` | Compare stacks, hosts or databases against real needs and write the decision record |
| `api-contract` | Design a REST API with one error format, pagination and auth, as an OpenAPI contract |
| `database-design` | Design a database schema that keeps bad data out, or find why a query is slow and fix it |
| `codebase-onboarding` | Map a codebase you did not write before you change it |

### Frontend, backend and database build skills

| Skill | Ask it to |
|---|---|
| `thin-slice-build` | Build an MVP or a feature in thin working slices, with a commit after each |
| `frontend-build` | Build a page or component with every state, every screen size and keyboard access |
| `backend-build` | Build an endpoint, webhook or job that validates input and checks permissions |
| `database-migration` | Change a live schema with zero downtime and a tested way back |
| `git-workflow` | Write clean commits and pull requests, fix merge conflicts and recover lost work |

### Code review, debugging, refactoring and upgrade skills

| Skill | Ask it to |
|---|---|
| `pull-request-review` | Review a diff or pull request and rank what must be fixed before merge |
| `debug-and-fix` | Reproduce a bug, find the root cause and fix it with a test |
| `safe-refactor` | Clean up or upgrade working code without changing what it does |
| `dependency-upgrade` | Update packages in small safe steps and clear npm audit or pip audit findings |

### Testing skills with Playwright and test first habits

| Skill | Ask it to |
|---|---|
| `test-strategy` | Decide what to test at which level and write unit and integration tests that catch real bugs |
| `browser-e2e-test` | Drive the running app in a browser with Playwright and bring back screenshots |
| `verify-before-done` | Prove the work runs before anyone calls it done |

### CI, release, deploy, launch and monitoring skills

| Skill | Ask it to |
|---|---|
| `ci-pipeline` | Set up GitHub Actions or another CI so every pull request is linted, tested and built |
| `release-checklist` | Pick the next version, write the changelog and run a go or no go check |
| `deploy-and-rollback` | Deploy to production with a preflight check, a smoke test and a rollback plan |
| `website-launch-checklist` | Check a new site, a redesign or a migration for redirects, indexing, tracking and forms |
| `monitoring-and-logging` | Add uptime checks, error tracking, useful logs and a few alerts that matter |
| `production-incident` | Handle a site that is down, then write the post mortem |
| `project-handover` | Write the readme, the runbook and the handover notes the next person needs |

## The web development agent team

Seven Claude Code subagents that work like a small web studio. Talk to the lead. It plans the job, hands each part to a specialist, checks what comes back and gives you one answer. More in [docs/agent-team.md](docs/agent-team.md).

| Agent | Talk to it when |
|---|---|
| `tech-lead` | A request covers planning, building, testing and release and you want one plan and one answer |
| `architect` | You need a stack choice, an API contract, a schema plan or a map of old code |
| `frontend-developer` | You need a page, a component or a form built or fixed |
| `backend-developer` | You need an endpoint, a job, a login flow or a database change |
| `code-reviewer` | You want a change read before it merges. It cannot edit files |
| `qa-engineer` | You want tests written, the app driven in a browser or a bug reproduced |
| `release-manager` | You are about to release, deploy, launch a site or hand a project over |

## A worked example

One request to the `pull-request-review` skill, with a six line diff and no repository behind it. The diff added a Flask endpoint that lets a logged in customer view one invoice.

```python
@app.route("/invoices/<invoice_id>")
@login_required
def invoice_detail(invoice_id):
    row = db.execute("SELECT * FROM invoices WHERE id = " + invoice_id).fetchone()
    return jsonify(dict(row))
```

The verdict it returned, unedited.

> **Verdict: needs rework, don't merge.** The endpoint has two must-fix security holes. With either one, a logged-in customer can read other customers' invoices, and the first one can expose the whole database.

The first three of its five findings, unedited.

| Level | Where | What fails and how | Fix |
|---|---|---|---|
| **Must fix** | `billing/views.py` line 4 | **SQL injection.** The ID from the address is pasted straight into the SQL. A logged-in user who requests `/invoices/0 OR 1=1` gets someone else's invoice. A `UNION SELECT` lets them read other tables, such as users or password hashes. | Use a bound parameter, like `db.execute("... WHERE id = ?", (invoice_id,))` (or `%s`, whichever your driver uses). Also declare the route as `<int:invoice_id>` so anything that isn't a number gets a 404 before reaching the database. |
| **Must fix** | `billing/views.py` line 4 | **No owner check.** The query looks up the invoice by ID alone. A customer who changes `/invoices/1001` to `/invoices/1002` reads another customer's invoice. This is true even after the injection is fixed. | Add the owner to the query: `WHERE id = ? AND customer_id = ?`, using the current user's ID. If nothing comes back, return 404 rather than 403, so the response doesn't reveal which invoice IDs exist. |
| **Should fix** | `billing/views.py` line 5 | **A missing invoice crashes the request.** When no row matches, `fetchone()` returns `None`, and `dict(None)` raises a `TypeError`. The user sees a 500 error instead of a 404. Once the owner check is in, every "not yours" request will take this path. | Check for an empty result and call `abort(404)` before building the JSON. |

It also asked three questions it could not settle from the diff, and it said plainly that it had read the code and run nothing. The full answer is in [docs/examples/pull-request-review.md](docs/examples/pull-request-review.md). For a second example see the launch check script run on a public test address in [docs/examples/website-launch-check.md](docs/examples/website-launch-check.md).

## How it behaves

Every skill restates your brief, reads the code before it plans and marks anything it could not check as not checked instead of guessing. It commits after each working step and never reports done on passing tests alone. Pushing, merging, deploying, tagging a release and removing anything that exists all wait for your yes. Secrets are compared by name and never printed.

## FAQ

### What are Claude Code skills?

A skill is a folder with a `SKILL.md` file that teaches Claude one job, such as reviewing a pull request. Claude reads the short description of every installed skill and loads the full method only when your request matches it. That keeps the context small and the method the same every time.

### How do I use a skill after installing?

Ask in plain words and Claude picks the skill. For a very small task Claude sometimes answers from its own knowledge without loading one. When you want the full method, call the skill by name, for example `/ship-it-webdev:pull-request-review` or `/ship-it-webdev:debug-and-fix`.

### Can Claude Code review a pull request?

Yes. Paste a diff, name a branch or point at files and ask for a review. The `pull-request-review` skill checks that the change does what was asked, then correctness, security, data safety, performance and tests, and proves each finding with a failure case. The `code-reviewer` agent does the same job with read only tools.

### Can Claude Code write and run Playwright tests?

Yes. The `browser-e2e-test` skill starts your app, walks the flows users depend on and brings back screenshots at a phone and a desktop size with any console errors. Playwright has to be installed in your project. If it is missing, the skill gives you the install command and asks first.

### What is the difference between a skill and an agent?

A skill is a method that Claude follows inside your current conversation. An agent, also called a subagent, is a separate worker with its own role, tools and context that reports back when it is done. The seven agents here use the 25 skills, so you can work either way.

### Which frameworks and languages does it work with?

Any web stack. The skills teach method, not one framework. They name React, Next.js, Vue, Svelte, Astro, Node, Express, Django, FastAPI, Laravel, Rails, PostgreSQL, MySQL and SQLite where a detail differs, and they tell Claude to follow the patterns already in your codebase.

### Will it push, deploy or delete anything by itself?

No. It commits locally as it works. Pushing, merging, tagging, deploying, changing DNS and dropping data each stop for your yes, and a removal comes with a way to restore it where the system allows.

### Do I need to install anything for the scripts?

Only Python 3. The five scripts use the standard library. One suggests the next version from your git history, one compares setting names between a template and an environment without reading a value, one checks a live address before or after a launch, one checks GitHub Actions workflow files for common faults and one sums up a server access log.

### Does it work outside Claude Code?

The skills are plain Markdown in the open Agent Skills format, so other tools that read `SKILL.md` folders can use them. The plugin commands and the agents need Claude Code.

### Is it free?

Yes. Everything here is under the MIT licence. You only need your own Claude plan.

## More Claude skills from Rank Arrow

All sets install the same way and work together. The hub that lists them all is [Rank Arrow · Claude Skills](https://github.com/threadali/rankarrow-claude-skills).

| Skill set | What it helps with |
|---|---|
| [Pixel Perfect](https://github.com/threadali/pixel-perfect-design-claude-skills) | Design |
| [Fast Lane](https://github.com/threadali/fast-lane-performance-claude-skills) | Web performance and Core Web Vitals |
| [Locked Down](https://github.com/threadali/locked-down-security-claude-skills) | Security |
| [Page One](https://github.com/threadali/page-one-seo-claude-skills) | SEO audits, keyword research, topical maps and content briefs |
| [Answerable](https://github.com/threadali/answerable-aeo-claude-skills) | Getting cited by ChatGPT, Perplexity and Google AI Overviews |
| [SEO Agency Autopilot](https://github.com/threadali/seo-agency-autopilot-claude-skills) | Running an SEO agency day to day |
| [Converted](https://github.com/threadali/converted-cro-claude-skills) | Conversion rate optimisation |
| [Measured](https://github.com/threadali/measured-analytics-claude-skills) | Analytics and tracking |
| [Human Touch](https://github.com/threadali/human-touch-copywriting-claude-skills) | Copywriting that reads like a person |
| [Click Magnet](https://github.com/threadali/click-magnet-ads-claude-skills) | Paid ads |
| [Feed Worthy](https://github.com/threadali/feed-worthy-social-claude-skills) | Social media content |
| [Inbox Ready](https://github.com/threadali/inbox-ready-email-claude-skills) | Email marketing |
| [Press Worthy](https://github.com/threadali/press-worthy-pr-claude-skills) | Digital PR and earned coverage |
| [Pipeline Full](https://github.com/threadali/pipeline-full-sales-claude-skills) | Sales |
| [Scroll Stopper](https://github.com/threadali/scroll-stopper-video-claude-skills) | Short video |

## Why I built this

I run an SEO agency, and we build the sites and tools we work on. Claude writes code fast. Fast code that nobody checked costs more than slow code, so my team works by a few plain rules. Spec first, thin slices, a commit after every working step, and nobody says done until the app has been opened and used. I wanted Claude to work the same way, so what it hands back is something you can ship.

## Contributing

Ideas and fixes are welcome as issues or pull requests. Please follow the [Contributor Covenant](https://www.contributor-covenant.org/). Report security problems privately through GitHub security advisories. To check the repo before a pull request run `python scripts/validate.py`.

## Credits

Made by Ali Sheikh. [Rank Arrow](https://rankarrow.com) · [LinkedIn](https://www.linkedin.com/in/thread-ali/) · [YouTube](https://www.youtube.com/@AliSheikhSEO) · [Facebook](https://www.facebook.com/AliSheikhSEO/)

**License** [MIT](LICENSE)
