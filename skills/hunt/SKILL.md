---
name: hunt
description: Find real bugs and worthwhile improvements in a codebase, prove each one by running it, and write a detailed report with fix options and costs. Use when asked to find bugs, issues or improvements in a repo, find something to contribute to an open source project, or audit code quality. For vulnerabilities use secure.
---

# Hunt

Needs a scouted repo (`GUIDE.md`). If there is none, run the scout skill first.

`embo` below means `"${CLAUDE_PLUGIN_ROOT}/bin/embo"`.

## 1. Build the sandbox

- `embo doctor` once per machine. Stop if it does not print SAFE.
- `embo prep SLUG --image IMAGE -- INSTALL COMMAND`. Internet is on for this step only, so turn package install scripts off (`--ignore-scripts` or the equivalent).
- Run the project's own test suite with `embo run SLUG --name base -- COMMAND`. Explain every failure before going on. An unexplained baseline proves nothing.

Never run the repo's code outside `embo run`. If the sandbox is missing, stop and say so.

## 2. Look for broken promises

A bug is a gap between what the project promises and what it does. So collect promises first: docs, examples, type signatures, error messages, the specs it claims to follow. Then test them.

Read [bug-classes.md](../../references/bug-classes.md) and work through the classes that fit this code. The highest-yield moves:

1. **Run the documented examples exactly as written.**
2. **Compare with the real thing.** If the code reimplements git, YAML, a shell or a spec, run both on thousands of random inputs.
3. **Find the sibling that was missed.** Read recent fixes, then look for the same mistake elsewhere.
4. **Follow the failure path.** What is left behind when step 3 of 5 throws?

Give each candidate a one-line guess of what is wrong and how to show it. Do not write it up yet.

## 3. Prove

Use the prove skill on every candidate. Expect most to die. Three proven bugs beat thirty guesses.

## 4. Report

Save each survivor as `findings/NAME.json` (format: [finding.md](../../references/finding.md)). Then `embo check SLUG` and `embo report SLUG`.

Tell the user: how many candidates, how many proven, what each one means in a sentence, which to contribute first and why, and what you did not look at.

If a candidate turns out to be a security hole, move it to the secure skill. Do not open a public issue about it.
