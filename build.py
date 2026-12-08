#!/usr/bin/env python3
"""Check entries.toml, then write README.md and entries.json from it.

    python3 build.py              write README.md and entries.json
    python3 build.py --check      fail if the committed files are out of date
    python3 build.py --links      check every link (add --base REF for new entries only)
    python3 build.py --selftest   run the built-in check of this script

Standard library only. Needs Python 3.11 or newer.
"""
import datetime
import json
import os
import re
import subprocess
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

ROOT = Path(__file__).parent
RAW_JSON = "https://raw.githubusercontent.com/awesome-hyperliquid-agents/awesome-hyperliquid-agents/main/entries.json"

# The allowed words for each fact, with their meaning. Printed in the README and the JSON.
FIELDS = {
    "license": {
        "question": "Is it open source?",
        "values": {
            "<SPDX id>": "Open source under that license, for example MIT.",
            "closed": "A product or service without open source.",
            "none": "Public code with no license file.",
            "n/a": "A documentation page.",
        },
    },
    "needs": {
        "question": "What do you need before it works?",
        "values": {
            "nothing": "No key and no account.",
            "api-key": "A key from the provider.",
            "account": "A sign-in with the provider.",
            "wallet-key": "A wallet or API wallet private key that the tool reads.",
        },
    },
    "funds": {
        "question": "Who can trade or move your funds through it?",
        "values": {
            "none": "It never touches a trading account.",
            "you": "The key stays on your own machine.",
            "delegated": "It trades for you and can send funds only to wallets you own, never to anyone else.",
            "custodial": "The service holds your funds, or can send them to an address that is not yours.",
        },
    },
    "simulate": {
        "question": "Can you test without real money?",
        "values": {
            "forward": "Trades virtual money at live prices.",
            "backtest": "Replays past data.",
            "testnet": "Runs on Hyperliquid's testnet.",
        },
    },
    "live": {
        "question": "Can it place real trades?",
        "values": {
            "no": "It cannot place real trades.",
            "approval": "It asks you before each trade or strategy.",
            "auto": "It trades without asking each time once set up. This includes SDKs, command lines and frameworks that your own code drives.",
        },
    },
}
INTERFACES = {"mcp-remote", "mcp-local", "skill", "cli", "sdk", "api", "file", "app", "docs"}
CHECKS = {"ran", "read"}
REQUIRED = ("name", "url", "section", "description", "interface", "license",
            "needs", "funds", "simulate", "live", "source", "verified", "check")
OPTIONAL = ("repo", "by_maintainer")
BANNED = re.compile(r"(?<![\w-])(best|leading|#1|fastest|powerful|revolutionary|cutting-edge|seamless)(?![\w-])", re.I)
TRACKING = re.compile(r"^(utm_.*|ref|referral|referrer|aff|affiliate|invite|invite_code)$", re.I)
REFERRAL_PATH = re.compile(r"/(join|ref|referral|invite)/[^/]+/?$", re.I)  # e.g. app.hyperliquid.xyz/join/CODE
LICENSE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.+-]*$")
REPO = re.compile(r"^[\w.-]+/[\w.-]+$")


def link_problem(url):
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.netloc:
        return "must be an https link"
    for key, _ in parse_qsl(parts.query, keep_blank_values=True):
        if TRACKING.match(key):
            return f"carries a tracking or referral tag ({key})"
    if REFERRAL_PATH.search(parts.path):
        return "is a referral or invite path"
    return None


def validate(data):
    """Return a list of problems. An empty list means the data file is good."""
    problems = []
    sections = {s.get("id"): s for s in data.get("section", [])}
    if not sections:
        problems.append("no [[section]] tables")
    seen_urls, seen_names = {}, {}
    for i, e in enumerate(data.get("entry", []), 1):
        who = f"entry {i} ({e.get('name', '?')})"
        bad = lambda msg: problems.append(f"{who}: {msg}")
        missing = [k for k in REQUIRED if k not in e]
        if missing:
            bad("missing " + ", ".join(missing))
            continue
        unknown = [k for k in e if k not in REQUIRED + OPTIONAL]
        if unknown:
            bad("unknown field " + ", ".join(unknown))
        if e["section"] not in sections:
            bad(f"unknown section {e['section']!r}")
        for key in ("url", "source"):
            problem = link_problem(e[key])
            if problem:
                bad(f"{key} {problem}")
        d = e["description"]
        if "\n" in d or not d.endswith(".") or d[:1].islower():
            bad("description must be one line, start with a capital and end with a period")
        if BANNED.search(d):
            bad(f"description uses a banned word ({BANNED.search(d).group(0)})")
        if not e["interface"] or not set(e["interface"]) <= INTERFACES:
            bad(f"interface must be a list from {sorted(INTERFACES)}")
        lic = e["license"]
        if lic not in ("closed", "none", "n/a") and not LICENSE.match(lic):
            bad(f"license {lic!r} is not a license id, closed, none or n/a")
        for key in ("needs", "funds", "live"):
            if e[key] not in FIELDS[key]["values"]:
                bad(f"{key} must be one of {sorted(FIELDS[key]['values'])}")
        if not isinstance(e["simulate"], list) or not set(e["simulate"]) <= set(FIELDS["simulate"]["values"]):
            bad(f"simulate must be a list from {sorted(FIELDS['simulate']['values'])}")
        if e["check"] not in CHECKS:
            bad(f"check must be one of {sorted(CHECKS)}")
        if not isinstance(e["verified"], datetime.date):
            bad("verified must be a date, written as 2026-12-08 with no quotes")
        if "repo" in e and not REPO.match(e["repo"]):
            bad("repo must look like owner/name")
        if e["live"] != "no" and e["funds"] == "none":
            bad("a tool that can trade live cannot have funds = none")
        if (e["interface"] == ["docs"]) != (lic == "n/a"):
            bad("license n/a is for documentation pages (interface = [\"docs\"]) and only for them")
        for seen, key, value in ((seen_urls, "url", e["url"].rstrip("/").lower()),
                                 (seen_names, "name", e["name"].lower())):
            if value in seen:
                bad(f"same {key} as {seen[value]}")
            seen[value] = who
    return problems


def ordered(data):
    """Entries in section order, then alphabetical ignoring case."""
    rank = {s["id"]: n for n, s in enumerate(data["section"])}
    return sorted(data["entry"], key=lambda e: (rank[e["section"]], e["name"].casefold()))


def anchor(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def tags(e):
    if e["interface"] == ["docs"]:
        return ""
    parts = [e["license"], f"needs: {e['needs']}", f"funds: {e['funds']}"]
    if e["simulate"]:
        parts.append("simulate: " + ", ".join(e["simulate"]))
    parts.append(f"live: {e['live']}")
    if e.get("by_maintainer"):
        parts.append("maintainer's own")
    return "<br>\n  " + " · ".join(f"`{p}`" for p in parts)


def render_readme(data):
    entries = ordered(data)
    contents, body, group = [], [], None
    for s in data["section"]:
        mine = [e for e in entries if e["section"] == s["id"]]
        if not mine:
            continue
        if s.get("group"):
            if s["group"] != group:
                contents.append(f"- [{s['group']}](#{anchor(s['group'])})")
                body.append(f"## {s['group']}\n")
            contents.append(f"  - [{s['title']}](#{anchor(s['title'])})")
            body.append(f"### {s['title']}\n")
        else:
            contents.append(f"- [{s['title']}](#{anchor(s['title'])})")
            body.append(f"## {s['title']}\n")
        group = s.get("group")
        if s.get("intro"):
            body.append(s["intro"] + "\n")
        body.append("\n".join(f"- [{e['name']}]({e['url']}) - {e['description']}{tags(e)}" for e in mine) + "\n")
    legend = ["| Tag | Question | Words |", "| --- | --- | --- |"]
    for key, f in FIELDS.items():
        words = "; ".join(f"`{w}`: {m[0].lower()}{m[1:].rstrip('.')}" for w, m in f["values"].items())
        legend.append(f"| `{key}` | {f['question']} | {words} |")
    out = (ROOT / "readme.template.md").read_text()
    for marker, value in (("<!--count-->", str(len(entries))),
                          ("<!--reviewed-->", data["list"]["reviewed"].isoformat()),
                          ("<!--json-->", RAW_JSON),
                          ("<!--contents-->", "\n".join(contents)),
                          ("<!--legend-->", "\n".join(legend)),
                          ("<!--entries-->", "\n".join(body).rstrip())):
        out = out.replace(marker, value)
    return "<!-- Generated by build.py from entries.toml. Edit entries.toml or readme.template.md, not this file. -->\n" + out


def render_json(data):
    entries = []
    for e in ordered(data):
        row = {k: e[k] for k in REQUIRED if k != "verified"}
        if "repo" in e:
            row["repo"] = e["repo"]
        row["verified"] = e["verified"].isoformat()
        row["by_maintainer"] = bool(e.get("by_maintainer"))
        entries.append(row)
    doc = {
        "list": data["list"]["name"],
        "about": data["list"]["about"],
        "maintainer": data["list"]["maintainer"],
        "license": data["list"]["license"],
        "reviewed": data["list"]["reviewed"].isoformat(),
        "notice": "Tags repeat what each project says or what was read in its code. They are not an audit.",
        "fields": FIELDS,
        "interfaces": sorted(INTERFACES),
        "sections": [{k: s[k] for k in ("id", "title", "group") if k in s} for s in data["section"]],
        "entries": entries,
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def fetch(url, token=None):
    """Return (status, note). Status 0 means no answer at all."""
    headers = {"User-Agent": "awesome-hyperliquid-agents link check", "Accept": "*/*"}
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=25) as r:
            return r.status, r.read(200_000) if "api.github.com" in url else b""
    except urllib.error.HTTPError as err:
        return err.code, b""
    except Exception as err:  # DNS failure, timeout, TLS error
        return 0, str(err).encode()


def check_links(data, base=None):
    """Print a Markdown report. Exit code 1 when something is broken."""
    entries = ordered(data)
    if base:  # only entries whose link is new compared with the base branch
        old = subprocess.run(["git", "show", f"{base}:entries.toml"], capture_output=True, text=True)
        known = {e["url"] for e in tomllib.loads(old.stdout).get("entry", [])} if old.returncode == 0 else set()
        entries = [e for e in entries if e["url"] not in known]
    token = os.environ.get("GITHUB_TOKEN")
    year_ago = (datetime.date.today() - datetime.timedelta(days=365)).isoformat()
    broken, unclear = [], []
    for e in entries:
        for url in dict.fromkeys((e["url"], e["source"])):
            status, _ = fetch(url)
            if status in (404, 410) or status >= 500 or status == 0:
                broken.append(f"{e['name']}: {url} answered {status or 'nothing'}")
            elif status >= 400:  # 401, 403, 405, 429: often a bot wall or a POST-only endpoint
                unclear.append(f"{e['name']}: {url} answered {status}")
        if "repo" in e:
            status, raw = fetch(f"https://api.github.com/repos/{e['repo']}", token)
            if status == 200:
                repo = json.loads(raw)
                if repo.get("archived"):
                    broken.append(f"{e['name']}: {e['repo']} is archived")
                elif (repo.get("pushed_at") or "9999")[:10] < year_ago:
                    broken.append(f"{e['name']}: {e['repo']} had its last push on {repo['pushed_at'][:10]}")
            elif status == 404:
                broken.append(f"{e['name']}: repo {e['repo']} not found")
            else:
                unclear.append(f"{e['name']}: GitHub answered {status} for {e['repo']}")
    print(f"Checked {len(entries)} entries.\n")
    for title, rows in (("Needs a fix or removal", broken), ("Could not be checked by a script", unclear)):
        if rows:
            print(f"### {title}\n\n" + "\n".join(f"- {r}" for r in rows) + "\n")
    return 1 if broken else 0


def selftest():
    good = {
        "list": {"name": "x", "about": "x", "maintainer": "x", "license": "CC0-1.0", "reviewed": datetime.date(2026, 1, 1)},
        "section": [{"id": "a", "title": "Alpha"}, {"id": "b", "title": "Beta", "group": "Group"}],
        "entry": [
            {"name": "zed", "url": "https://example.com/z", "section": "a", "description": "Does a thing.",
             "interface": ["api"], "license": "MIT", "needs": "nothing", "funds": "none", "simulate": [],
             "live": "no", "source": "https://example.com/z", "verified": datetime.date(2026, 1, 1), "check": "read"},
            {"name": "Alpha", "url": "https://example.com/a", "section": "a", "description": "Trades for you.",
             "interface": ["cli"], "license": "closed", "needs": "wallet-key", "funds": "you", "simulate": ["testnet"],
             "live": "auto", "source": "https://example.com/a", "verified": datetime.date(2026, 1, 1), "check": "read"},
        ],
    }
    assert validate(good) == [], validate(good)
    assert [e["name"] for e in ordered(good)] == ["Alpha", "zed"], "alphabetical, ignoring case"
    assert "`simulate: testnet`" in tags(good["entry"][1]) and "simulate" not in tags(good["entry"][0])

    def broken(**change):
        entry = {**good["entry"][0], **change}
        return validate({**good, "entry": [entry]})

    assert broken(needs="a password"), "unknown word must be refused"
    assert broken(url="https://example.com/z?utm_source=x"), "tracking tag must be refused"
    assert broken(url="https://example.com/z?ref=abc"), "referral tag must be refused"
    assert broken(url="https://example.com/join/ABC"), "referral path must be refused"
    assert broken(description="The best tool."), "banned word must be refused"
    assert broken(description="no capital."), "lowercase start must be refused"
    assert broken(live="auto"), "live trading with funds = none must be refused"
    assert broken(license="n/a"), "n/a is only for docs pages"
    assert broken(section="nope"), "unknown section must be refused"
    assert broken(extra="x"), "unknown field must be refused"
    assert validate({**good, "entry": good["entry"] + [dict(good["entry"][0])]}), "duplicate must be refused"
    print("selftest passed")


def main(argv):
    if "--selftest" in argv:
        return selftest()
    data = tomllib.loads((ROOT / "entries.toml").read_text())
    problems = validate(data)
    if problems:
        print("entries.toml has problems:\n" + "\n".join(f"- {p}" for p in problems), file=sys.stderr)
        return 1
    if "--links" in argv:
        base = argv[argv.index("--base") + 1] if "--base" in argv else None
        return check_links(data, base)
    stale = []
    for name, text in (("README.md", render_readme(data)), ("entries.json", render_json(data))):
        path = ROOT / name
        if "--check" in argv:
            if not path.exists() or path.read_text() != text:
                stale.append(name)
        else:
            path.write_text(text)
    if stale:
        print(f"{', '.join(stale)} out of date. Run: python3 build.py", file=sys.stderr)
        return 1
    print(f"{len(data['entry'])} entries OK")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
