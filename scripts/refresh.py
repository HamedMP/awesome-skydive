"""Append verified public metadata to the feed. Never run third-party code."""
import collections
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
FEED = ROOT / "UPDATES.md"
INDEXES = [
    "RealtimeAgents/awesome-skydive-agents",
    "manuelpaulo/awesome-skydive-alternatives",
    "LambdaHumanoid/Awesome-skydive-robotics",
]
CASES = "Wanli-Lee/awesome-skydive"
GH = "https://github.com/"
SLUG = r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_][A-Za-z0-9_.-]{0,99}"
OSS = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "MPL-2.0", "ISC",
       "GPL-2.0", "GPL-3.0", "AGPL-3.0", "LGPL-3.0", "Unlicense"}
OUTCOMES = {"reported": "Reported done", "partial": "Partial",
            "blocked": "Blocked", "unknown": "Unclear"}
SECTIONS = ["New demos", "New projects", "Latest releases"]
START = "2026-12-20T16:50:00Z"


def api(path, raw=False):
    args = ["gh", "api", "--hostname", "github.com", path]
    if raw:
        args += ["-H", "Accept: application/vnd.github.raw+json"]
    result = subprocess.run(args, check=True, stdout=subprocess.PIPE, timeout=45)
    if len(result.stdout) > 16000000:
        raise ValueError("Unexpected response size")
    return result.stdout.decode() if raw else json.loads(result.stdout)


def plain(value):
    # Escape Markdown, inline HTML, mentions and auto-links in third-party text.
    s = " ".join(value.split())
    if not s or len(s) > 200 or re.search(r"https?://|www\.|[\u202a-\u202e\u2066-\u2069]", s, re.I):
        raise ValueError("Not a short public label")
    return "".join(ch if ch.isalnum() or ch in " ,'!?" else f"&#{ord(ch)};" for ch in s)


def repos(text):
    return {s.lower() for s in re.findall(r"https://github\.com/(" + SLUG + r")(?=[/\s)#?\x22>]|$)", text)}


def project(info, readme):
    slug = info["full_name"]
    license_id = (info.get("license") or {}).get("spdx_id")
    if (not re.fullmatch(SLUG, slug) or info["fork"] or info["archived"]
            or info["private"] or info.get("disabled") or not info.get("language")
            or license_id not in OSS or info.get("size", 0) < 10):
        return None
    context = (str(info.get("description") or "") + " " + readme[:3500]).lower()
    if "skydive" not in context or not re.search(r"computer.use|voice|desktop|screen|android|iphone|robot", context):
        return None
    if re.search(r"\b(awesome|airdrop|coupon|cracked|torrent|billing guide|keygen)\b", context[:350]):
        return None
    kind = "Client or integration" if re.search(r"skydive access|client for (openai )?skydive|skydive client|requires skydive", context) else "Related project"
    return f"[{slug}]({GH}{slug}) · {plain(info['language'])} · {license_id} · {kind}"


def demo(case):
    src = case["source"]
    m = re.fullmatch(r"https://x\.com/([a-zA-Z0-9_]{1,15})/status/([0-9]{16,21})", src["url"])
    if not m or src["platform"] != "X" or not re.fullmatch(r"SD-\d{3,8}", case["id"]):
        return None
    label = plain(case["en"]["title"])
    outcome = OUTCOMES[case["status"]]
    return f"[{label}]({src['url']}) · &#64;{m[1]} · {outcome} · {case['id']}"


def release(slug, item):
    tag = item.get("tagName") or ""
    if (not re.fullmatch(SLUG, slug) or not re.fullmatch(r"[a-zA-Z0-9_+.-]{1,70}", tag)
            or tag in {".", ".."} or item.get("isPrerelease") or item.get("isDraft")
            or (item.get("publishedAt") or "") < START):
        return None
    url = GH + slug + "/releases/tag/" + quote(tag, safe="")
    return f"{item['publishedAt'][:10]} · [{slug} {tag}]({url})"


def releases(slugs):
    slugs = sorted(slugs)
    for off in range(0, len(slugs), 20):
        batch = slugs[off:off+20]
        fields = []
        for i, slug in enumerate(batch):
            assert re.fullmatch(SLUG, slug)
            owner, name = slug.split("/")
            fields.append(f'r{i}:repository(owner:"{owner}",name:"{name}")' +
                          '{nameWithOwner latestRelease{tagName publishedAt isPrerelease isDraft}}')
        result = subprocess.run(["gh","api","graphql","-f","query=query{"+" ".join(fields)+"}"],
                                stdout=subprocess.PIPE, timeout=60)
        data = json.loads(result.stdout).get("data") or {}
        if not any(data.values()):
            raise RuntimeError("Unable to read release metadata")
        for repo in data.values():
            if repo and repo.get("latestRelease"):
                line = release(repo["nameWithOwner"], repo["latestRelease"])
                if line:
                    yield line


def sections(text):
    result = {key: [] for key in SECTIONS}
    heading = None
    for line in text.splitlines():
        if line.startswith("## "):
            heading = line[3:]
        if heading in result and line.startswith("- "):
            result[heading].append(line[2:])
    return result


def render(groups):
    text = """# Latest additions

[Home](README.md) · [Project reviews](PROJECTS.md) · [Use cases](USE-CASES.md)

This hourly supplement keeps the reviewed snapshot separate. New projects require an open-source license, code and corroboration from public indexes or GitHub search. Releases link to the latest stable version observed per repository. Publication dates are UTC.

X demos come from [Wanli-Lee’s task archive](https://github.com/Wanli-Lee/awesome-skydive) under its [MIT license](LICENSE-WANLI). Outcomes follow the source reports. See [coverage and limitations](SOURCES.md).
"""
    for heading in SECTIONS:
        text += "\n## " + heading + "\n\n"
        rows = groups[heading]
        text += "".join("- " + line + "\n" for line in rows) if rows else "No new entries yet.\n"
    return text


def main():
    old = FEED.read_text() if FEED.exists() else ""
    groups = sections(old)
    core = (ROOT / "PROJECTS.md").read_text()
    known = repos(core + "\n" + (ROOT / "README.md").read_text() + "\n" + old)
    cases = "\n".join(f.read_text() for f in (ROOT / "cases").glob("*.md")) + "\n" + old
    links = set(re.findall(r"x\.com/\w+/status/(\d+)", cases))
    ids = set(re.findall(r"\bSD-\d+\b", cases))
    errors = []

    def source_error(label, exc):
        errors.append(label)
        print(f"::warning::{label} failed ({type(exc).__name__})")

    try:
        # Keep the original attribution. Stop importing if the upstream license changes.
        revision = api(f"repos/{CASES}/commits/HEAD")["sha"]
        assert re.fullmatch(r"[a-f0-9]{40}", revision)
        def upstream(path):
            return api(f"repos/{CASES}/contents/{path}?ref={revision}", raw=True)
        if upstream("LICENSE").strip() != (ROOT/"LICENSE-WANLI").read_text().strip():
            raise ValueError("Upstream license changed")
        additions = []
        for row in upstream("data/cases.jsonl").splitlines():
            case = json.loads(row)
            if case["id"] in ids:
                continue
            try:
                line = demo(case)
            except (KeyError, ValueError, TypeError):
                continue
            if line:
                status = case["source"]["url"].split("/")[-1]
                if status not in links:
                    links.add(status)
                    ids.add(case["id"])
                    additions.append(line)
        if len(additions) > 100:
            raise ValueError("Review unusually large source change")
        groups["New demos"][:0] = reversed(additions)
    except Exception as exc:
        source_error("Demo archive", exc)

    counts = collections.Counter()
    for slug in INDEXES:
        try:
            counts.update(repos(api(f"repos/{slug}/readme", raw=True)))
        except Exception as exc:
            source_error(slug, exc)
    try:
        query = quote("skydive in:name,description,topics fork:false archived:false stars:>=5")
        search = api(f"search/repositories?q={query}&sort=updated&per_page=100")
        counts.update({r["full_name"].lower() for r in search["items"]})
    except Exception as exc:
        source_error("GitHub search", exc)
    added = []
    for slug in sorted(k for k in counts if k not in known and counts[k] >= 2)[:50]:
        try:
            meta = api("repos/"+slug)
            if meta["full_name"].lower() in known or meta["full_name"].lower() != slug:
                continue
            line = project(meta, api("repos/"+slug+"/readme",raw=True))
            if line:
                added.append(line)
                known.add(slug)
        except subprocess.CalledProcessError:
            continue
        except Exception as exc:
            source_error("Project check", exc)
    if len(added) <= 50:
        groups["New projects"][:0] = added
    else:
        errors.append("Unexpected project count")
    try:
        tracked = repos(core) | repos("\n".join(groups["New projects"]))
        current = {next(iter(repos(line))):line for line in groups["Latest releases"]}
        for line in releases(tracked):
            current[next(iter(repos(line)))] = line
        groups["Latest releases"] = sorted(current.values(), reverse=True)
    except Exception as exc:
        source_error("Release checks", exc)
    new = render(groups)
    assert sections(new) == groups
    assert all(len(lines)==len(set(lines)) for lines in groups.values())
    if new != old:
        FEED.write_text(new)
    print({k:len(v) for k,v in groups.items()})
    if errors:
        print("Incomplete sources:", ", ".join(errors))
        if new == old or len(errors) >= 5:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
