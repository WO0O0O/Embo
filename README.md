<p align="center"><img src="assets/hero.svg" width="100%" alt="Embo. Hunt bugs. Bring proof. A wanted poster of a beetle in a wide steel hat, stamped proven."></p>

Embo is a set of [Claude Code](https://code.claude.com/docs) skills for finding bugs in open source projects and security holes in your own apps.

It learns the project first and writes you a guide to it. It then hunts, and throws out anything it cannot show happening in a sealed sandbox. For what is left, it drafts a fix, a test and a pull request for you to review.

[Quick start](#quick-start) · [The hunt](#the-hunt) · [What a finding holds](#what-a-finding-holds) · [Safety](#safety) · [Limits](#limits)

## Quick start

You need a Mac with Apple silicon and macOS 26 or later, Python 3.9 or later, git, and Apple's free [`container`](https://github.com/apple/container) tool:

```bash
brew install container
container system start
```

Then, inside Claude Code:

```text
/plugin marketplace add WO0O0O/Embo
/plugin install embo@embo
```

And ask:

```text
Scout vercel-labs/skills, then hunt for bugs I could fix.
```

## The hunt

| Skill | What it does |
|---|---|
| `/embo:scout` | Learns the repo, its rules and its promises. Writes `GUIDE.md`, with questions to test yourself |
| `/embo:hunt` | Looks for bugs and improvements |
| `/embo:secure` | Reviews your own app's code for security holes, and keeps them private |
| `/embo:prove` | Asks seven questions and drops anything that fails one |
| `/embo:fix` | Writes a fix and a test, checks both, and drafts the pull request |

Claude does the judging. A small Python program, [`bin/embo`](bin/embo), does what should not be left to judgement:

| Command | Job |
|---|---|
| `embo scope` | Clones the repo and pins the commit |
| `embo map` | Lists languages, TODOs and the files that get fixed most |
| `embo doctor` | Checks the sandbox is sealed |
| `embo prep` | Installs dependencies in the sandbox |
| `embo run` | Runs a command offline in a fresh copy and saves the log |
| `embo check` | Refuses findings with missing fields or no proof |
| `embo report` | Writes `REPORT.md`, quoting code from the pinned commit |

## What a finding holds

The code, the issue, what should happen and who says so, why it matters, a plain-words version, who hits it, and the steps to see it.

Then every fix worth considering, with its cost in effort, time, space and risk. Embo names the **best** fix and the **appropriate** one. They are usually the same. They differ when the best fix needs a decision that belongs to the maintainer.

`embo check` turns a finding away unless its test really started on the pinned commit and failed. If a fix is claimed, the same check needs a passing run of that exact patch.

## Safety

- **Strangers' code stays in the sandbox.** Each run gets its own small virtual machine with no internet, no admin rights, none of your environment variables and only a throwaway copy of the project. If the sandbox is missing, nothing runs.
- **Installing dependencies is the exception.** `embo prep` has internet access, which can include your home network. The skill tells Claude to turn install scripts off.
- **Nothing is posted for you.** The skills stop at a draft, and tell Claude to ask before each push, PR or comment.
- **Security findings stay private.** `embo check` rejects any marked public. Hunts are saved in `~/embo-hunts`, outside this repo.
- **`secure` reads code and tests local copies.** Use it on software you own or have permission to test.

## Limits

- Version 0.1. It has been used on one open source project so far. `secure` has not yet been tried on a real app.
- `embo check` confirms that a proof exists and failed or passed as expected. It cannot tell whether the test failed for the right reason. You still need to read it.
- The sandbox is built from the pinned commit, but a project's install step can change files in it before the tests run.
- The sandbox works only on Apple silicon Macs for now.
- A hunt covers part of a codebase, and says which part. No findings does not mean no bugs.

## Tests

```bash
python3 -m unittest discover -s tests
```

## Credits

The shape of Embo was inspired by [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) by Sachin Sharma, which covers attacking live web targets. Embo's text and code were written separately.

It is named after the *Star Wars* bounty hunter. It is an independent project, not connected to Lucasfilm, Disney or Anthropic.

[MIT licence](LICENSE)
