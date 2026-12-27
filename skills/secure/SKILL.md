---
name: secure
description: Security review of source code the user owns or is allowed to test, covering access control, injection, secrets, webhooks, payments, AI features and dependencies, with every finding proven and a fix drafted. Use for a security audit of the user's own app or SaaS, a pre-launch security pass, or when a hunt in an open source repo turns up a vulnerability. Reads code and tests local copies only; never attacks a live site.
---

# Secure

`embo` below means `"${CLAUDE_PLUGIN_ROOT}/bin/embo"`.

## Limits

- Test only a local copy in the sandbox. Send nothing to a live site, a hosted database or a third party's server, even one the user owns, unless they name that target and approve it in this session.
- Never print a secret. Give the file, line and type, then tell the user to rotate it. Deleting it from the code is not enough, because git history keeps it.
- Someone else's project: findings are private. Follow `SECURITY.md`, or GitHub private reporting if it is on. If there is neither, draft a short message asking the maintainer for a private contact, with no details in it. Never open a public issue, PR or fork branch that reveals the hole.
- Prove impact with the smallest harmless demonstration. Do not write a weaponised exploit.

## 1. Map the trust boundaries

Scout first (`--mode own` for the user's apps). Then list:

- **Entry points:** routes, server actions, webhooks, uploads, CLI arguments, files, queue messages, model output
- **Valuables:** other users' data, money, credentials, sending mail, running code
- **Checks:** for each path from an entry point to a valuable, the exact line that decides whether it is allowed

A path with no such line is the first candidate.

## 2. Hunt

Read [security-classes.md](../../references/security-classes.md) and take the classes that match the stack. For the user's own app cover every matching class and record a verdict for each: safe with `file:line`, finding, or not checked. Silence is not a pass.

## 3. Prove and report

Use the prove skill, plus these:

- **Access control** needs two accounts: A reads or changes something of B's, and B's data shows up. A missing check with no crossing shown is low at most.
- **Reachable:** show the path from untrusted input to the bad line. A dangerous function nobody can reach is a note.
- **Dependencies:** an advisory counts only if the vulnerable code path is used.

Set `kind: security` and `channel: private`. Rate severity by what an attacker gets and what they need first. `REPORT.md` then holds live vulnerabilities, so keep it out of git.
