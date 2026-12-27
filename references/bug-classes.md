# Bug classes

Take the classes that fit the code. Each gives the smell and the quickest way to prove it.

## Promises
- **Docs and code disagree.** Run every documented example, flag and default. Check the examples in schemas and `--help` too.
- **Spec drift.** The code follows an old version of a format or API. Fetch the current spec and list each accepted form.
- **Silent skip.** `continue`, an empty `catch` or `?? []` drops user input without a word. Feed it something slightly off and see if anyone is told.
- **Success reported on failure.** Exit code 0, `ok: true` or a green tick after an error.

## Inputs
- **Empty, one, many.** Zero items, one item, duplicates, the maximum.
- **Malformed outside data.** JSON that parses but has the wrong shape: `null` in an array, a string where a list belongs. TypeScript types do not check this at run time.
- **Text.** Accents, emoji, NFC and NFD, BOM, CRLF, trailing spaces, very long lines.
- **Numbers and dates.** Zero treated as missing, floats for money, time zones, daylight saving, month ends.
- **Paths.** Spaces, `..`, a trailing slash, symlinks, case-insensitive disks, Windows separators, a folder whose name starts with `..`.
- **URLs.** Encoded slashes, ports, user info, fragments, `www.`, trailing slashes.

## State
- **Half-finished work.** Kill or throw between two writes. Is the file cut short, or the lock left behind?
- **Two at once.** Run the command twice in parallel. Look for read, change, write with no lock.
- **Stale cache.** Change the source and see whether the cache key notices. Look for cached failures.
- **Round trip.** Save then load, export then import, install then remove. Do you end where you began?

## Async and resources
- **Missing await**, and promises nobody handles.
- **No timeout** on network calls or child processes.
- **Leaks.** Temp folders, handles, listeners or timers left after an error.
- **One failure cancels everything**, or leaves the other tasks running unseen.

## Reimplementations
Any hand-written parser, matcher, escaper or version comparer. Run it beside the real tool on thousands of random inputs and list the disagreements. Then shrink each to its smallest case and judge whether it matters.

## Siblings
- The same mistake elsewhere: search for the pattern a recent fix removed.
- Two code paths for one job (interactive and `--json`, project and global, create and update) where only one got the fix.

## Improvements
Report one only with a measurement or a named user who is stuck.
- **Slow.** Work repeated in a loop, quadratic growth, blocking start-up. Measure at a realistic size.
- **Large.** A heavy dependency for a small job.
- **Error messages** that hide the cause or the next step.
- **Missing test** for behaviour that broke before.
- **Docs** that leave out a step a newcomer needs.

Style, renames and rewrites are not findings.
