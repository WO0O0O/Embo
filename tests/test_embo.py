"""Run with: python3 -m unittest discover -s tests"""
import contextlib, importlib.machinery, importlib.util, io, json, os, subprocess, tempfile, unittest
from pathlib import Path
from unittest import mock

BIN = Path(__file__).resolve().parents[1] / "bin" / "embo"
loader = importlib.machinery.SourceFileLoader("embo", str(BIN))
embo = importlib.util.module_from_spec(importlib.util.spec_from_loader("embo", loader))
loader.exec_module(embo)

FAKE_CONTAINER = """#!/bin/sh
echo "$@" >> "$FAKE_LOG"
exit "${FAKE_EXIT:-0}"
"""


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.repo = self.tmp / "my app"
        self.repo.mkdir()
        self.git("init", "-q")
        (self.repo / "a.py").write_text("one\ntwo ``` ticks\nthree\n")
        (self.repo / "test_a.py").write_text("# TODO: more\n")
        self.git("add", ".")
        self.git("commit", "-qm", "fix: first")
        fake = self.tmp / "fakebin"
        fake.mkdir()
        (fake / "container").write_text(FAKE_CONTAINER)
        (fake / "container").chmod(0o755)
        self.calls = self.tmp / "calls"
        env = {"EMBO_HOME": str(self.tmp / "hunts"), "FAKE_LOG": str(self.calls),
               "PATH": f"{fake}:{os.environ['PATH']}"}
        patcher = mock.patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.assertEqual(self.embo("scope", str(self.repo), "--mode", "own")[0], 0)
        self.hunt = self.tmp / "hunts" / "my-app"

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com",
                        "-c", "commit.gpgsign=false", *args], cwd=self.repo, check=True)

    def embo(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = embo.main(list(args))
        return code, out.getvalue()

    def prep(self):
        code, out = self.embo("prep", "my-app", "--image", "img", "--", "true")
        self.assertEqual(code, 0, out)

    def finding(self, **change):
        commit = json.loads((self.hunt / "scope.json").read_text())["commit"]
        for name, code in (("before", 1), ("after", 0)):
            (self.hunt / "evidence" / f"{name}.log").write_text(f"# run x\n# commit {commit}\n\n# exit {code} after 1.0s\n")
        f = {k: "text" for k in embo.TEXT_FIELDS}
        f.update(kind="bug", severity="low", channel="public", use_cases=["u"], steps=["s"],
                 duplicates_checked=["d"], code=[{"file": "a.py", "start": 1, "end": 2}],
                 fixes=[{"name": "A", "what": "w | pipe", "cost": dict.fromkeys(embo.COST_FIELDS, "none")}],
                 best_fix="A", appropriate_fix="A", proof={"before": "before.log", "after": "after.log"})
        f.update(change)
        (self.hunt / "findings" / "f.json").write_text(json.dumps(f))
        return self.embo("check", "my-app")


class Targets(Base):
    def test_accepts_only_github_and_local_repos(self):
        self.assertEqual(embo.parse_target("o/r"), ("o__r", "https://github.com/o/r.git"))
        self.assertEqual(embo.parse_target("https://github.com/o/r.git")[0], "o__r")
        for bad in ("ext::sh -c id", "--upload-pack=x", "https://evil.example/o/r", "o/..", "git@github.com:o/r", "/nope"):
            with self.assertRaises(embo.EmboError, msg=bad):
                embo.parse_target(bad)

    def test_hunt_name_cannot_escape(self):
        for bad in ("../x", "/etc", "", "a/b"):
            self.assertEqual(self.embo("map", bad)[0], 2)

    def test_map(self):
        code, out = self.embo("map", "my-app")
        self.assertEqual(code, 0)
        self.assertIn("| `a.py` | 3 | 1 | 1 |", out)
        self.assertIn("1 test files", out)


class Sandbox(Base):
    def test_run_is_offline_and_locked_down(self):
        self.prep()
        self.assertEqual(self.embo("run", "my-app", "--name", "x", "--", "echo", "a b", "--flag")[0], 0)
        prep, run = self.calls.read_text().splitlines()
        self.assertNotIn("--network none", prep)
        for flag in ("--network none", "--cap-drop ALL", "--read-only ", "-u 1000:1000", "--rm", "/embo:ro"):
            self.assertIn(flag, run)
        self.assertTrue(run.endswith("echo a b --flag"))
        self.assertNotIn(f"{self.hunt / 'src'}:", prep + run)
        self.assertNotIn(f"{self.hunt / 'box'}:", run)
        self.assertEqual(list(self.hunt.glob("run-*")), [])

    def test_exit_code_and_commit_are_recorded(self):
        self.prep()
        with mock.patch.dict(os.environ, {"FAKE_EXIT": "7"}):
            self.assertEqual(self.embo("run", "my-app", "--name", "x", "--", "false")[0], 7)
        log = (self.hunt / "evidence" / "x.log").read_text()
        self.assertIn("# exit 7 after", log)
        self.assertIn("# commit ", log)

    def test_failed_prep_leaves_no_sandbox(self):
        with mock.patch.dict(os.environ, {"FAKE_EXIT": "1"}):
            self.assertEqual(self.embo("prep", "my-app", "--image", "img", "--", "false")[0], 2)
        self.assertEqual(list(self.hunt.glob("box*")), [])
        self.assertEqual(self.embo("run", "my-app", "--name", "x", "--", "true")[0], 2)

    def test_refuses_without_container_tool(self):
        self.prep()
        with mock.patch.object(embo.shutil, "which", return_value=None):
            code, out = self.embo("run", "my-app", "--name", "x", "--", "touch", str(self.tmp / "ran"))
        self.assertEqual(code, 2)
        self.assertIn("nothing was run", out)
        self.assertFalse((self.tmp / "ran").exists())

    def test_log_name_cannot_escape(self):
        self.prep()
        self.assertEqual(self.embo("run", "my-app", "--name", "../x", "--", "true")[0], 2)


class Findings(Base):
    def test_complete_finding_passes_and_quotes_the_real_file(self):
        code, out = self.finding()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.embo("report", "my-app")[0], 0)
        report = (self.hunt / "REPORT.md").read_text()
        self.assertIn("````py\n   1  one\n   2  two ``` ticks\n````", report)
        self.assertIn("w \\| pipe", report)

    def test_rejects(self):
        cases = {
            "no proof": dict(proof={}),
            "missing log": dict(proof={"before": "nope.log"}),
            "before run passed": dict(proof={"before": "after.log"}),
            "after run failed": dict(proof={"before": "before.log", "after": "before.log"}),
            "log outside evidence": dict(proof={"before": "../scope.json"}),
            "lines out of range": dict(code=[{"file": "a.py", "start": 1, "end": 99}]),
            "file outside repo": dict(code=[{"file": "../scope.json", "start": 1, "end": 1}]),
            "empty field": dict(so_what=" "),
            "no duplicate search": dict(duplicates_checked=[]),
            "unknown fix": dict(best_fix="B"),
            "no cost": dict(fixes=[{"name": "A", "what": "w"}]),
            "public security": dict(kind="security"),
        }
        for name, change in cases.items():
            with self.subTest(name):
                self.assertEqual(self.finding(**change)[0], 1)

    def test_rejects_evidence_from_another_commit(self):
        self.finding()
        log = self.hunt / "evidence" / "before.log"
        log.write_text("# run x\n# commit 0000\n\n# exit 1 after 1.0s\n")
        self.assertEqual(self.embo("check", "my-app")[0], 1)

    def test_unproven_finding_is_held_back(self):
        self.finding(proof={}, title="Secret guess")
        self.assertEqual(self.embo("report", "my-app")[0], 1)
        report = (self.hunt / "REPORT.md").read_text()
        self.assertIn("0 proven", report)
        self.assertNotIn("Secret guess", report)

    def test_empty_hunt_is_not_a_pass(self):
        self.assertEqual(self.embo("check", "my-app")[0], 1)


if __name__ == "__main__":
    unittest.main()
