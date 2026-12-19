"""Read-only evidence collector and validator for the manual triage preview."""
import argparse
import json
import os
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

UPSTREAM = "permitzip/mutinybim"
REGISTER = "5hyycjb77y/mutinybim-ideas"
ROOT = Path("/tmp/gh-aw/agent")
CLOSE = re.compile(r"(?im)^\s*(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+(?:https://github\.com/permitzip/mutinybim/issues/)?#?(\d+)\b")
REPLACEMENT = re.compile(r"^included in #(\d+)\b", re.I)
REPRO = re.compile(r"steps to reproduce|\brepro(?:duction|duces?|ducible)?\b", re.I)
CLAIM_ID = re.compile(r"\bIDEA-\d+\b",re.I)
NEW = "new documented repro"
VERIFY = "linked PR merged; issue still open"
LIMIT = 8
# Same hook is being edited by open PR #1446; not proven duplicate.
KNOWN_REVIEW = {1586: 1446}

def get(path, **params):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "mutiny-triage-preview"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = Request("https://api.github.com/" + path + ("?" + urlencode(params) if params else ""), headers=headers)
    with urlopen(request, timeout=20) as response:
        return json.load(response)

def search(query, per_page=50):
    result = get("search/issues", q=query, per_page=per_page, sort="updated", order="desc")
    if result.get("incomplete_results"):
        raise RuntimeError("GitHub search returned incomplete results; don't start agent")
    return result["items"], result["total_count"]

def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def own_url(repo, kind, number):
    return f"https://github.com/{repo}/{kind}/{int(number)}"

def body(row):
    return row.get("body") or ""

def collect(issues, prs, claims, now):
    since = now - timedelta(days=7)
    pr_by_id = {p["number"]:p for p in prs}
    claimed_ideas = {m.upper() for c in claims for m in CLAIM_ID.findall(c["title"])}
    linked = {}
    for p in prs:
        for n in CLOSE.findall(body(p)):
            linked.setdefault(int(n), []).append(p)
    groups = {}
    out = []
    skipped = Counter()
    for issue in issues:
        n = issue["number"]
        text = body(issue)
        labels = {x["name"].casefold() for x in issue.get("labels", [])}
        if issue.get("state") != "open":
            continue
        if issue.get("assignees") or labels & {"claimed","needs check-in"} or claimed_ideas.intersection(m.upper() for m in CLAIM_ID.findall(issue["title"]+" "+text)):
            skipped["claimed"] += 1
            continue
        if labels & {"duplicate","invalid","wontfix"}:
            skipped["suppressed label"] += 1
            continue
        if n in KNOWN_REVIEW:
            skipped["known overlap, review first"] += 1
            continue
        related = linked.get(n, [])
        if any(p["state"] == "open" for p in related):
            skipped["open linked PR"] += 1
            continue
        landed = []
        for p in related:
            m = REPLACEMENT.match(p["title"])
            parent = pr_by_id.get(int(m[1])) if m else None
            merged = parent if parent and parent["pull_request"].get("merged_at") else p
            stamp = merged["pull_request"].get("merged_at")
            if stamp and since <= when(stamp) <= now:
                landed.append((stamp, merged["number"], p["number"]))
        link = own_url(UPSTREAM,"issues",n)
        if landed:
            stamp, parent, original = max(landed)
            card = groups.setdefault(parent, {"id":f"verify-{parent}","shelf":"decision","trigger":VERIFY,
                "time":stamp,"title":pr_by_id[parent]["title"][:140],"urls":[own_url(UPSTREAM,"pull",parent)],"context":[]})
            card["urls"].append(link)
            if original != parent:
                card["urls"].append(own_url(UPSTREAM,"pull",original))
            card["context"].append({"title":issue["title"][:140],"excerpt":text[:650]})
        elif related:
            # A closed PR alone isn't a handback or proof the work is available.
            skipped["linked status requires review"] += 1
        elif since <= when(issue["created_at"]) <= now and REPRO.search(text):
            out.append({"id":f"issue-{n}","shelf":"hands","trigger":NEW,"time":issue["created_at"],
                "title":issue["title"][:140],"urls":[link],"context":[{"excerpt":text[:1100]}]})
        else:
            skipped["no qualifying event"] += 1
    out = sorted(out,key=lambda x:(x["time"],x["id"]),reverse=True)[:5]
    decisions = sorted(groups.values(),key=lambda x:(x["time"],x["id"]),reverse=True)[:3]
    for card in decisions:
        card["urls"] = list(dict.fromkeys(card["urls"]))[:8]
        card["context"] = card["context"][:3]
    return (out+decisions)[:LIMIT], dict(skipped)

def acquire(now):
    start = (now-timedelta(days=7)).date().isoformat()
    sources = {
        "issues":f"repo:{UPSTREAM} is:issue is:open updated:>={start}",
        "opened":f"repo:{UPSTREAM} is:pr is:open updated:>={start}",
        "merged":f"repo:{UPSTREAM} is:pr is:merged merged:>={start}",
        "closed":f"repo:{UPSTREAM} is:pr is:closed is:unmerged closed:>={start}",
        "claims":f"repo:{REGISTER} is:issue is:open",
    }
    data = {k:search(v) for k,v in sources.items()}
    # A completeness gap in PR search must never be represented as "unclaimed".
    # Conservatively keep missing older links as a human-review question.
    rows, skipped = collect(data["issues"][0],sum((data[k][0] for k in ("opened","merged","closed")),[]),data["claims"][0],now)
    return {"version":1,"observed_at":now.isoformat(),"coverage":{k:{"sampled":len(v[0]),"matched":v[1]} for k,v in data.items()},
            "skip_counts":skipped,"cards":rows}

def checked(feed, proposal):
    assert isinstance(proposal, dict) and set(proposal) == {"cards"}
    assert isinstance(proposal["cards"], list) and len(proposal["cards"]) <= 6
    eligible = {c["id"]:c for c in feed["cards"]}
    result, seen = [], set()
    for row in proposal["cards"]:
        assert isinstance(row, dict) and set(row) == {"id","reason","next"}
        card = eligible[row["id"]]
        assert row["id"] not in seen
        seen.add(row["id"])
        for key in ("reason","next"):
            text = row[key]
            assert isinstance(text,str) and 1 <= len(text) <= 190
            assert not re.search(r"[\x00-\x1f\x7f]|https?://|[@<>]", text)
        result.append({**{k:card[k] for k in ("id","shelf","title","trigger","urls")}, "reason":row["reason"],"next":row["next"]})
    assert all(n<=3 for n in Counter(c["shelf"] for c in result).values())
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("mode",choices=("collect","render"))
    parser.add_argument("--root",type=Path,default=ROOT)
    args=parser.parse_args()
    root=args.root
    if args.mode=="collect":
        root.mkdir(parents=True,exist_ok=True)
        evidence=acquire(datetime.now(timezone.utc))
        (root/"evidence.json").write_text(json.dumps(evidence,ensure_ascii=False))
        print(json.dumps({"coverage":evidence["coverage"],"cards":[c["id"] for c in evidence["cards"]]}))
        return
    feed=json.loads((root/"evidence.json").read_text())
    target=root/"preview.json"
    if feed["cards"] and not target.exists():
        raise RuntimeError("Candidates exist but the agent did not produce preview.json")
    rows=checked(feed,json.loads(target.read_text())) if target.exists() else []
    def esc(s):
        return re.sub(r"([\\`*_{}\[\]()<>!@|])",r"\\\1",s.replace("\n"," "))
    lines=["## Ideas triage: advisory preview","No GitHub or Pages changes. Evidence is a bounded sample; check for active work before claiming."]
    if not rows:
        lines.append("No validated agent cards. Check the agent step for a skip or failure.")
    for shelf,label in [("hands","Needs hands"),("decision","Needs a decision")]:
        lines += ["",f"### {label}"]
        for c in rows:
            if c["shelf"]!=shelf:
                continue
            links=" · ".join(f"[{u.rsplit('/',1)[1]}]({u})" for u in c["urls"])
            lines.append(f"- **{esc(c['title'])}**: {esc(c['reason'])} Next: {esc(c['next'])} ({links})")
    if summary:=os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary,"a") as f:
            f.write("\n".join(lines)+"\n")
    print("\n".join(lines))

if __name__=="__main__":
    main()
