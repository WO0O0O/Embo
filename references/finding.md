# Finding format

One JSON file per finding in `findings/`. `embo check` refuses any that are incomplete or unproven. `embo report` quotes the code from the pinned commit itself, so give line numbers, not pasted code.

```json
{
  "title": "What goes wrong, for whom",
  "kind": "bug | improvement | security",
  "class": "the class from the reference file",
  "severity": "critical | high | medium | low",
  "channel": "public | private",
  "code": [{ "file": "src/x.ts", "start": 60, "end": 70 }],
  "issue": "What the code does, and why. Name the line that causes it.",
  "expected": "What should happen, with the source that says so (link or file:line).",
  "so_what": "The consequence. What breaks, and does the user get told?",
  "meaning": "The same thing in plain words, for someone who has never seen this code.",
  "use_cases": ["A real person doing a real thing who hits this"],
  "steps": ["Exact steps to reproduce"],
  "fixes": [{
    "name": "Short name",
    "what": "What changes",
    "cost": {
      "effort": "Lines and files touched",
      "time": "Effect on run time",
      "space": "Effect on memory, disk or bundle size",
      "risk": "What could break, and for whom"
    }
  }],
  "best_fix": "name of a fix above",
  "appropriate_fix": "name of a fix above",
  "why_this_fix": "Why, and why they differ if they do",
  "proof": { "before": "x-before.log", "after": "x-after.log", "patch": "x.patch" },
  "duplicates_checked": ["What was searched, and the nearest match"]
}
```

`proof.before` must be a run that fails and `proof.after` one that passes, both on the pinned commit. Leave `after` and `patch` out until a fix is tested. `patch` names a file in `patches/`, and editing it means running it again. Exit codes from 124 up mean a crash or timeout, so they are not proof.

## Severity

| Level | Bug | Security |
|---|---|---|
| critical | Destroys data or breaks the main use for most people | Anyone can take over accounts, run code or take money |
| high | Wrong results or lost work in common use, no warning | One user reaches another's private data |
| medium | A documented feature fails, a workaround exists | Needs special access or a click, limited damage |
| low | Rare, cosmetic or clearly reported to the user | Hardening, no direct harm shown |

When torn between two, pick the lower.
