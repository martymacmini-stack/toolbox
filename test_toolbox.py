"""Offline checks of toolbox.py: python3 test_toolbox.py (works on a copy, touches nothing)."""
import contextlib, io, json, shutil, subprocess, tempfile, unittest
from pathlib import Path

import toolbox as tb

GOOD = {"name": "Alpha", "link": "https://github.com/a/alpha", "area": "Electronics", "job": "draws circuit boards", "kind": "app",
        "runs_on": ["Mac"], "cost": "free", "licence": "MIT", "stage": "saved", "why": "for later", "saved": "2026-01-02"}


class Rules(unittest.TestCase):
    def bad(self, **k):
        t = {**GOOD, **k}
        return tb.problems({"alpha": {x: v for x, v in t.items() if v is not None}})

    def test_rules(self):
        self.assertEqual(self.bad(), [])
        for k in tb.FIELDS:
            self.assertTrue(self.bad(**{k: None}), k)
        for k, v in (("area", "Cars"), ("kind", "x"), ("stage", "x"), ("runs_on", ["Amiga"]), ("runs_on", "Mac"), ("saved", "soon"), ("link", "ftp://x"),
                     ("extra", "x"), ("why", "ask me@example.com"), ("note", "call +380 44 000 00 00"), ("stage", "rejected")):
            self.assertTrue(self.bad(**{k: v}), (k, v))
        self.assertEqual(self.bad(stage="rejected", reason="too slow"), [])

    def test_same_link(self):
        for other in ("http://www.github.com/A/Alpha/", "https://github.com/a/alpha.git", "https://github.com/a/alpha/tree/main"):
            self.assertTrue(tb.problems({"alpha": GOOD, "beta": {**GOOD, "link": other}}), other)
        self.assertEqual(tb.problems({"alpha": GOOD, "beta": {**GOOD, "link": "https://github.com/a/alpha/tree/main/sub"}}), [])

    def test_order_and_search(self):
        T = {s.replace(" ", "-"): {**GOOD, "name": s, "stage": s, "link": "https://x.io/" + s[:3], "reason": "slow"} for s in tb.L["stages"]}
        T["other"] = {**GOOD, "name": "Zeta", "area": "Fitness", "job": "shows exercises", "runs_on": ["phone"], "why": "sport"}
        self.assertEqual([i for i, _ in tb.find(T, "circuit board")], ["tried", "saved", "rejected"])
        self.assertEqual([i for i, _ in tb.find(T, "exercise", on="phone")], ["other"])
        self.assertEqual(tb.find(T, "gardening"), [])
        self.assertEqual(tb.find(T, "circuit", on="phone"), [])

    def test_readme(self):
        r = tb.readme({"alpha": {**GOOD, "job": "a|b"}}, {"tools": {"alpha": {"warn": "link is dead (404)"}}})
        self.assertIn("a\\|b", r); self.assertIn("link is dead", r); self.assertIn("Nothing yet in: 3D & mechanics", r)

    def test_links(self):
        import urllib.error
        def fake(url, accept=""):
            if "gone" in url:
                raise urllib.error.HTTPError(url, 404, "", {}, None)
            if "down" in url:
                raise OSError("offline")
            return 200, b'{"license": {"spdx_id": "GPL-3.0"}, "archived": false}'
        keep, tb.fetch = tb.fetch, fake
        try:
            T = {"a": GOOD, "b": {**GOOD, "link": "https://gone.io"}, "c": {**GOOD, "link": "https://down.io"}, "d": {**GOOD, "link": "https://ok.io"}}
            H = tb.links(T, {"tools": {"c": {"warn": "old mark"}}})["tools"]
        finally:
            tb.fetch = keep
        self.assertEqual([H[k].get("warn") for k in "abcd"], ["licence is now GPL-3.0", "link is dead (404)", "old mark", None])


class Commands(unittest.TestCase):
    def run_in_copy(self, *steps):
        """[(exit ok, text)] of commands run in a scratch copy with its own git."""
        with tempfile.TemporaryDirectory() as d:
            d = Path(d) / "t"; (d / "tools").mkdir(parents=True)
            for f in ("toolbox.py", "lists.json"):
                shutil.copy(tb.ROOT / f, d)
            (d / "README.md").write_text("x\n")
            (d / "tools" / "alpha.json").write_text(json.dumps(GOOD))
            for c in (["init", "-q"], ["config", "user.name", "t"], ["config", "user.email", "t@t"], ["add", "."], ["commit", "-qm", "x"]):
                subprocess.run(["git", "-C", str(d), *c], check=True)
            out = []
            for s in steps:
                r = subprocess.run(["python3", str(d / "toolbox.py"), *s], capture_output=True, text=True)
                clean = not subprocess.run(["git", "-C", str(d), "status", "--porcelain", "tools", "README.md"], capture_output=True, text=True).stdout
                out.append((r.returncode == 0, r.stdout + r.stderr, clean, sorted(p.stem for p in (d / "tools").glob("*.json"))))
            return out

    def test_add_set(self):
        full = ["--name", "Beta Tool", "--area", "Other", "--job", "does b", "--kind", "website", "--on", "browser,phone", "--cost", "free",
                "--licence", "closed", "--why", "later", "--local"]
        r = self.run_in_copy(["add", "https://b.io", "--name", "B", "--local"], ["add", "https://b.io", *full], ["add", "https://b.io/", *full],
                             ["add", "https://c.io", *full[:-1], "--id", "gamma", "--area", "Cars", "--local"],
                             ["set", "beta-tool", "--stage", "rejected", "--local"], ["set", "beta-tool", "--stage", "rejected", "--reason", "slow", "--local"],
                             ["set", "beta-tool", "--stage", "tried", "--local"], ["set", "nope", "--stage", "tried", "--local"], ["check"])
        self.assertEqual([x[0] for x in r], [False, True, False, False, False, True, True, False, True], [x[1] for x in r])
        self.assertTrue(all(x[2] for x in r), "a command left uncommitted changes")
        self.assertIn("--area", r[0][1]); self.assertIn("already", r[2][1])
        self.assertEqual(r[-1][3], ["alpha", "beta-tool"]); self.assertNotIn("slow", r[6][1])


if __name__ == "__main__":
    unittest.main()
