---
name: prove
description: Decide whether a suspected bug, improvement or vulnerability is real before anyone writes it up or reports it. Use on every candidate from hunt or secure, and whenever the user asks if a bug is real, reproducible, already reported or worth reporting.
---

# Prove

Your job here is to kill the candidate. What survives gets reported under a real person's name.

`embo` below means `"${CLAUDE_PLUGIN_ROOT}/bin/embo"`.

## The seven questions

Ask in order. Stop at the first "no".

1. **Can I show it?** Write a small script that uses the public entry point (CLI, API, page) and exits non-zero when the bug happens. Run `embo run SLUG --name NAME-before --with script -- COMMAND`.
2. **Does the control pass?** Include a nearby input that works today. If both fail, the script or the setup is wrong. Read the log and confirm it failed for the reason you claim.
3. **Who says it is wrong?** Point to a doc, spec, type, test or the project's own behaviour elsewhere. "I would have done it differently" is not a source. Fetch the current spec instead of trusting memory.
4. **Is it deliberate?** Check tests, comments, `git log -S'the line'` and closed issues. When tests and docs disagree, that is a finding. Say which one looks stale.
5. **Is it new?** Search open and closed issues and PRs with several wordings, including the function name and the error text. Read the diffs of open PRs that touch the same file. Check the default branch still has it.
6. **Would a real user hit it?** Describe the person and what they were doing. If you need an absurd setup, drop it.
7. **Would the maintainer want it?** Compare the fix size with the benefit, and with what they merged lately.

An improvement passes question 1 with a measurement: before, after, same input, several runs.

## Record

- Survivor: write the finding with its evidence logs and the searches you ran.
- Dead: add one line to `DROPPED.md` with the question that killed it, so nobody hunts it again. If new evidence turns up, reopen it.

Never soften a "no" into "could potentially". Either it happens or it is dropped.
