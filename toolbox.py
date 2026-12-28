#!/usr/bin/env python3
"""A register of useful tools. Source = tools/<id>.json, one file per tool; README.md is generated from them.

  toolbox.py list [--area A] [--on DEVICE]            every tool, tried ones first
  toolbox.py search WORDS [--area A] [--on DEVICE]    tried, saved; rejected ones last, with the reason
  toolbox.py add LINK --name N --area A --job "one sentence" --kind K --on Mac,PC --cost C --licence L --why "..."
                                                      (GitHub links: the licence is looked up; missing fields are named)
  toolbox.py set ID [--stage S] [--reason "..."] [--any other field]
  toolbox.py check                                    every rule on every file (GitHub runs this on each change)
  toolbox.py links [--if-older DAYS]                  dead links, archived repos, changed licences -> health.json
  toolbox.py build                                    README.md

add / set / links fetch first and push after; --local = this folder only. Allowed areas, kinds, devices, stages: lists.json.
Everything here is PUBLIC: nothing personal in any field. Python 3.9+, standard library only.
"""
import argparse, contextlib, datetime, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TOOLS, HEALTH, README = ROOT / "tools", ROOT / "health.json", ROOT / "README.md"
L = json.loads((ROOT / "lists.json").read_text(encoding="utf-8"))
FIELDS = ["name", "link", "area", "job", "kind", "runs_on", "cost", "licence", "stage", "why", "saved"]   # all required
OPTIONAL = ["reason", "note"]                                  # reason: required when rejected
PRIVATE = [(r"[\w.+-]+@[\w-]+\.\w{2,}", "an e-mail address"), (r"(?<![\w/.-])\+?\d[\d ()-]{8,}\d(?![\w/-])", "a long number")]


class Bad(Exception):
    pass


def norm(link):
    """One form per address, to find duplicates."""
    u = urllib.parse.urlsplit(link.strip())
    path = re.sub(r"/tree/(main|master)(?=/|$)", "", re.sub(r"\.git$", "", u.path.rstrip("/")))
    return (re.sub(r"^www\.", "", u.netloc) + path).lower()


def load():
    out = {}
    for f in sorted(TOOLS.glob("*.json")):
        try:
            out[f.stem] = json.loads(f.read_text(encoding="utf-8"))
        except ValueError as e:
            raise Bad("tools/%s: not valid JSON (%s)" % (f.name, e))
    return out


def problems(T):
    """Everything wrong with the register, one line each."""
    bad, seen = [], {}
    for i, t in T.items():
        say = lambda s: bad.append("%s: %s" % (i, s))
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i):
            say("file name must be lower-case words joined by -")
        if not isinstance(t, dict):
            say("must be an object")
            continue
        for k in FIELDS:
            if not t.get(k):
                say("missing: " + k)
        for k in t:
            if k not in FIELDS + OPTIONAL:
                say("unknown field: " + k)
        for k, v in t.items():
            if k != "runs_on" and not isinstance(v, str):
                say(k + " must be text")
        for k, allowed in (("area", "areas"), ("kind", "kinds"), ("stage", "stages")):
            if t.get(k) and t[k] not in L[allowed]:
                say("%s %r is not one of: %s" % (k, t[k], ", ".join(L[allowed])))
        on = t.get("runs_on")
        if on and (not isinstance(on, list) or [x for x in on if x not in L["runs_on"]]):
            say("runs_on must be a list of: " + ", ".join(L["runs_on"]))
        if t.get("stage") == "rejected" and not t.get("reason"):
            say("rejected needs a reason")
        if t.get("saved"):
            try:
                datetime.date.fromisoformat(str(t["saved"]))
            except ValueError:
                say("saved must be YYYY-MM-DD")
        link = t.get("link")
        if isinstance(link, str) and link:
            if not re.match(r"https?://[^/\s]+", link):
                say("link must start with http(s)://")
            elif norm(link) in seen:
                say("same link as " + seen[norm(link)])
            else:
                seen[norm(link)] = i
        for k, v in t.items():
            for rx, what in PRIVATE if isinstance(v, str) and k != "link" else ():
                if re.search(rx, v) and k != "saved":
                    say("%s holds %s; this register is public" % (k, what))
    return bad


def ranked(T, area=None, on=None):
    return sorted(((i, t) for i, t in T.items() if (not area or t["area"] == area) and (not on or on in t["runs_on"])),
                  key=lambda x: (L["stages"].index(x[1]["stage"]), x[1]["name"].lower()))


def find(T, words, area=None, on=None):
    """[(id, tool)]: more matching words first within each stage; words shorter than 3 letters are left out."""
    W = [w for w in re.findall(r"\w+", words.lower()) if len(w) > 2]
    hit = []
    for i, t in ranked(T, area, on):
        text = " ".join([i, t["name"], t["area"], t["job"], t["kind"], t["why"], t.get("note", "")]).lower()
        n = sum(w in text or (len(w) > 4 and w[:-1] in text) for w in W)
        if n:
            hit.append((L["stages"].index(t["stage"]), -n, i, t))
    return [(i, t) for _, _, i, t in sorted(hit, key=lambda x: x[:3])]


def health():
    try:
        return json.loads(HEALTH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def line(i, t, H):
    w = H.get("tools", {}).get(i, {}).get("warn")
    return "%s [%s] %s\n    %s\n    %s | %s | runs on %s | %s | %s\n    why: %s (%s)%s%s%s\n    %s" % (
        t["name"], i, "= " + t["stage"].upper(), t["job"], t["area"], t["kind"], ", ".join(t["runs_on"]), t["cost"], t["licence"],
        t["why"], t["saved"], "\n    note: " + t["note"] if t.get("note") else "",
        "\n    REJECTED: " + t["reason"] if t.get("reason") else "", "\n    WARNING: " + w if w else "", t["link"])


def readme(T, H):
    esc = lambda s: s.replace("|", "\\|").replace("\n", " ")
    o = ["# Toolbox", "", "Tools worth remembering, sorted by the job they do. %d so far." % len(T), "",
         "Asking an AI for help? Give it this link and say **check my tools first**; it finds its instructions in [CLAUDE.md](CLAUDE.md).", "",
         "_This page is generated from [`tools/`](tools): edit a file there, not this page._", ""]
    for a in L["areas"]:
        rows = ranked(T, a)
        if not rows:
            continue
        o += ["## " + a, "", "| Tool | What it does | Runs on | Cost, licence | Stage |", "|---|---|---|---|---|"]
        for i, t in rows:
            w = H.get("tools", {}).get(i, {}).get("warn")
            o.append("| [%s](%s) | %s%s | %s | %s, %s | %s%s%s |" % (
                esc(t["name"]), t["link"], esc(t["job"]), "<br>_%s_" % esc(t["note"]) if t.get("note") else "", ", ".join(t["runs_on"]),
                esc(t["cost"]), esc(t["licence"]), t["stage"], ": " + esc(t["reason"]) if t.get("reason") else "", "<br>⚠️ " + esc(w) if w else ""))
        o.append("")
    empty = [a for a in L["areas"] if not ranked(T, a)]
    if empty:
        o += ["Nothing yet in: " + ", ".join(empty) + ".", ""]
    o += ["Stages: **tried**, **saved** (not tried yet), **rejected** (with the reason).",
          "Links last checked: %s." % (H.get("checked") or "not yet"), ""]
    return "\n".join(o)


def put(path, text):
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        tmp = path.with_name(path.name + ".part")
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(path)


def git(*a, ok=True):
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, timeout=90,
                       env={**os.environ, "TZ": "UTC"})            # commit times say nothing about where they were made
    if ok and r.returncode:
        raise Bad("git %s: %s" % (a[0], (r.stderr or r.stdout).strip()[:300]))
    return r.stdout


@contextlib.contextmanager
def change(local, message):
    """Fetch, let the caller change files, check, rebuild the README, commit, push. One change at a time; a refused one leaves nothing."""
    import fcntl
    with open(ROOT / ".git" / "toolbox.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if git("status", "--porcelain", "tools", "health.json", "README.md", "lists.json"):
            raise Bad("there are uncommitted changes in " + str(ROOT))
        if not local:
            git("pull", "-q", "--rebase", "origin", "main")
        try:
            yield
            T = load()
            bad = problems(T)
            if bad:
                raise Bad("not saved:\n  " + "\n  ".join(bad))
            put(README, readme(T, health()))
        except BaseException:
            git("checkout", "-q", "--", "tools", "README.md", ok=False)
            git("clean", "-fdq", "tools", ok=False)
            raise
        git("add", "tools", "README.md", *(["health.json"] if HEALTH.exists() else []))
        if git("status", "--porcelain", "tools", "health.json", "README.md"):
            git("commit", "-q", "-m", message)
        if not local:
            git("push", "-q", "origin", "HEAD:main")


def fetch(url, accept="*/*"):
    q = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (toolbox link check)", "Accept": accept})
    with urllib.request.urlopen(q, timeout=25) as r:
        return r.status, r.read(400000)


def github(link):
    """Facts of a GitHub repo, or None when the link is something else."""
    m = re.match(r"https?://(?:www\.)?github\.com/([\w.-]+)/([\w.-]+)", link)
    if not m:
        return None
    d = json.loads(fetch("https://api.github.com/repos/%s/%s" % (m[1], re.sub(r"\.git$", "", m[2])), "application/vnd.github+json")[1])
    lic = (d.get("license") or {}).get("spdx_id")
    return {"licence": lic if lic and lic != "NOASSERTION" else None, "archived": bool(d.get("archived")), "about": d.get("description") or ""}


def links(T, H):
    """What is wrong with each link now. No answer (offline, busy, robots refused) is no verdict: the old mark stays."""
    out = {}
    for i, t in T.items():
        warn, old = "", H.get("tools", {}).get(i, {}).get("warn", "")
        try:
            g = github(t["link"])
            if g:
                if g["archived"]:
                    warn = "archived by its author"
                elif g["licence"] and g["licence"] != t["licence"]:
                    warn = "licence is now " + g["licence"]
            if not warn:
                fetch(t["link"])
        except urllib.error.HTTPError as e:
            warn = "link is dead (%d)" % e.code if e.code in (404, 410) else old
        except (OSError, ValueError):
            warn = old
        out[i] = {"warn": warn} if warn else {}
    return {"checked": datetime.date.today().isoformat(), "tools": out}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    for c in ("list", "search"):
        q = s.add_parser(c)
        if c == "search":
            q.add_argument("words", nargs="+")
        q.add_argument("--area", choices=L["areas"]); q.add_argument("--on", choices=L["runs_on"])
    for c in ("add", "set"):
        q = s.add_parser(c)
        q.add_argument("link" if c == "add" else "id")
        for k in ["name", "area", "job", "kind", "on", "cost", "licence", "stage", "why"] + OPTIONAL + (["link"] if c == "set" else ["id"]):
            q.add_argument("--" + k)
        q.add_argument("--local", action="store_true")
    q = s.add_parser("links"); q.add_argument("--if-older", type=int, default=0); q.add_argument("--local", action="store_true")
    s.add_parser("check"); s.add_parser("build")
    a = p.parse_args(argv)

    if a.cmd in ("list", "search"):
        T, H = load(), health()
        rows = ranked(T, a.area, a.on) if a.cmd == "list" else find(T, " ".join(a.words), a.area, a.on)
        print("\n".join(line(i, t, H) for i, t in rows) or "Nothing in the register fits.")
    elif a.cmd == "check":
        T = load(); bad = problems(T)
        print("\n".join(bad) or "%d tools, all fine" % len(T))
        return 1 if bad else 0
    elif a.cmd == "build":
        put(README, readme(load(), health()))
    elif a.cmd == "links":
        H = health()
        if a.if_older and H.get("checked") and (datetime.date.today() - datetime.date.fromisoformat(H["checked"])).days < a.if_older:
            return 0
        with change(a.local, "Link check"):
            H = links(load(), H)
            put(HEALTH, json.dumps(H, ensure_ascii=False, indent=2) + "\n")
        print(time.strftime("%F %T"), "checked", len(H["tools"]), "·", {i: v["warn"] for i, v in H["tools"].items() if v} or "no problems")
    else:
        given = {k: getattr(a, k) for k in ["name", "area", "job", "kind", "cost", "licence", "stage", "why"] + OPTIONAL if getattr(a, k) is not None}
        if a.on is not None:
            given["runs_on"] = [x.strip() for x in a.on.split(",") if x.strip()]
        if a.cmd == "add":
            t = {"link": a.link, "stage": "saved", "saved": datetime.date.today().isoformat(), **given}
            about = ""
            for i, x in load().items():
                if norm(x["link"]) == norm(a.link):
                    raise Bad("already in the register as %s (%s)" % (i, x["stage"]))
            try:
                g = github(a.link)
            except (OSError, ValueError):
                g = None
            if g:
                about = g["about"]
                if g["licence"]:
                    t.setdefault("licence", g["licence"])
            miss = [k for k in FIELDS if not t.get(k)]
            if miss:
                raise Bad("not saved, missing: %s%s" % (", ".join("--on" if k == "runs_on" else "--" + k for k in miss), "\nabout: " + about if about else ""))
            i = a.id or re.sub(r"[^a-z0-9]+", "-", t["name"].lower()).strip("-")
            if (TOOLS / (i + ".json")).exists():
                raise Bad("there is already a tool called " + i)
        else:
            i = a.id
            if a.link:
                given["link"] = a.link
            if not given:
                raise Bad("nothing to change")
        with change(a.local, ("Add " + t["name"]) if a.cmd == "add" else "%s: %s" % (i, ", ".join(sorted(given)))):
            f = TOOLS / (i + ".json")
            if a.cmd == "set":
                if i not in load():
                    raise Bad("no tool called " + i)
                t = dict(load()[i], **given)
                if t["stage"] != "rejected":
                    t.pop("reason", None)
            put(f, json.dumps({k: t[k] for k in FIELDS + OPTIONAL if t.get(k)}, ensure_ascii=False, indent=2) + "\n")
        print(line(i, load()[i], health()))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Bad as e:
        print(e, file=sys.stderr)
        sys.exit(1)
