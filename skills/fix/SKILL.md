---
name: fix
description: Write the fix and regression test for a proven finding, test it in the sandbox, and draft the pull request or private report for the user to review. Use after hunt or secure, or when the user says to fix a finding or prepare a contribution. Drafts only; never pushes, comments or opens anything without the user's explicit approval.
---

# Fix

`embo` below means `"${CLAUDE_PLUGIN_ROOT}/bin/embo"`.

## 1. Choose

List the real options with their cost in effort, run time, space and risk. Name two:

- **Best fix:** what you would do if this were your project.
- **Appropriate fix:** what to send now. Usually the same. It differs when the best fix changes a public API, needs a decision only the maintainer can make, or is too large for a first contribution. Say which reason applies.

## 2. Write

- One worktree and one patch per finding: `git -C src worktree add --detach ../wt-NAME HEAD`
- Smallest change that fixes the cause. Match the code around it. No drive-by edits.
- Add the regression test where the project's rules say tests go.

## 3. Test

Save the diff as `patches/NAME.patch`, then use `embo run SLUG --patch ...` to show all of these:

1. The new test fails without the fix (patch holding only the test).
2. The reproduction script passes with the fix. Name this log `NAME-after`. If the patch changes, run it again.
3. Full suite, lint, format, type check and build match the baseline.

Run independent parts at the same time. Each run gets its own copy, so they cannot disturb each other.

## 4. Draft

Write `drafts/NAME.md`: branch name, commit message, PR title and body. Follow the project's template and commit rules. Body: the problem, how to reproduce it, the cause, the fix, what was tested. Keep it short, in the user's voice, and claim only what a log shows.

- If the project asks for AI use to be disclosed, disclose it. If it bans AI-written work, stop and tell the user.
- State side effects on people who do not have the bug, and any test that failed, even if it also fails without the change.
- Say which drafts conflict with each other, and the order to send them.
- Warn about anything that blocks a merge, such as commit signing or an open PR touching the same lines.
- For security in someone else's project, draft a private report, not a PR.
- Add "Be ready to answer": the three questions a reviewer is likely to ask, with answers, so the user can defend the change.

## 5. Stop

Show the user the draft and the diff. They review and reword. Forking, pushing, opening a PR, commenting and emailing each need their clear yes for that specific item.
