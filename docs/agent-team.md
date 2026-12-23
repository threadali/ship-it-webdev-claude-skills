# The agent team

A team of Claude Code agents that work like a small web studio. You talk to the tech lead. The lead plans the work, hands each part to the right specialist, checks what comes back and gives you one result. Nothing is pushed, deployed or published without your approval.

| Agent | Does | Skills it uses |
|---|---|---|
| `tech-lead` | Plans, hands off, checks and reports back | feature-spec, task-breakdown, verify-before-done, and the rest through the team |
| `architect` | Chooses the stack, writes the API contract, plans schema changes, maps old code | codebase-onboarding, architecture-decision, api-contract, database-design, database-migration |
| `frontend-developer` | Builds pages, components and forms on every state and size | frontend-build, thin-slice-build, debug-and-fix, git-workflow |
| `backend-developer` | Builds endpoints, jobs, auth and database changes | backend-build, database-design, database-migration, dependency-upgrade, thin-slice-build, debug-and-fix, git-workflow |
| `code-reviewer` | Reads every change and reports ranked findings. Read only | pull-request-review, test-strategy, safe-refactor |
| `qa-engineer` | Plans and writes tests, drives the app in a browser, gives the final check | test-strategy, browser-e2e-test, debug-and-fix, verify-before-done |
| `release-manager` | Versions, changelogs, deploys, launches, incidents and handover | release-checklist, ci-pipeline, deploy-and-rollback, website-launch-checklist, monitoring-and-logging, production-incident, project-handover |

## How a job flows
1. You ask the lead, for example "add password reset to this app".
2. The lead restates the brief in five lines, writes the spec and breaks it into tasks.
3. The architect settles the contract. Frontend and backend build against it at the same time, each on its own files.
4. The reviewer reads each change. The QA engineer proves the flow in a browser.
5. The release manager prepares the version, the deploy steps and the way back, then stops for your yes.
6. You get one answer with the conclusion first, then what can be used now, then open questions with a recommended answer for each.

## Hand-off rules every agent follows
- Two agents never edit the same file at the same time.
- Work is committed after every working step. You approve anything that is pushed, merged, deployed or published.
- Removing or switching off something that exists needs your yes, with a restorable option offered.
- Missing information is marked as an assumption or "not checked", never invented.
- Nobody reports done on tests alone. Someone started the app and used it.
- Secrets are never printed, pasted or committed.
