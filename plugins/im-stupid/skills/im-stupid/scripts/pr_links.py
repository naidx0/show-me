#!/usr/bin/env python3
"""Read one GitHub.com PR and format a small Markdown proof line. Never posts."""
import argparse
import json
from pathlib import PurePosixPath
import re
import subprocess
from urllib.parse import quote

PR = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)/pull/([1-9][0-9]*)", re.ASCII)


def gh(*args, raw=False):
    result = subprocess.run(["gh", *args], capture_output=True, timeout=30, check=True)
    return result.stdout.decode("utf-8") if raw else json.loads(result.stdout)


def safe_label(name):
    return re.sub(r"([^\w ./-])", r"\\\1", " ".join(name.split()))


def render(pr, job=None, source=None, expected=None):
    match = PR.fullmatch(pr["url"])
    sha = pr["headRefOid"]
    if not match or not re.fullmatch("[0-9a-f]{40}", sha) or pr["state"] not in ("OPEN", "CLOSED", "MERGED"):
        raise ValueError("Expected a GitHub.com PR and full head SHA")
    if expected and sha != expected:
        raise ValueError("PR head differs from the tested revision")
    repo, number = match.groups()
    base = "https://github.com/" + repo
    state = "draft" if pr.get("isDraft") and pr["state"] == "OPEN" else pr["state"].lower()
    parts = [f"[PR #{number}]({pr['url']}) · {state}",
             f"[{sha[:8]}]({base}/commit/{sha})"]
    if job:
        checks = [c for c in pr["statusCheckRollup"] if c.get("name") == job]
        if len(checks) != 1:
            raise ValueError("Choose one unique check name from --list-jobs")
        url = checks[0].get("detailsUrl") or ""
        run = re.fullmatch(re.escape(base) + r"/actions/runs/\d+/job/(\d+)", url)
        if not run:
            raise ValueError("No same-repository GitHub Actions job URL for this check")
        info = gh("api", "--hostname", "github.com", f"repos/{repo}/actions/jobs/{run[1]}")
        if info["head_sha"] != sha or info["html_url"] != url or info["name"] != job:
            raise ValueError("Job or revision mismatch. Inspect merge and head runs separately.")
        status = info["conclusion"] or info["status"]
        if not re.fullmatch("[a-z_]+", status):
            raise ValueError("Unknown job status")
        parts.append(f"[{safe_label(job)} · {status}]({url})")
    if source:
        lines = re.fullmatch(r"([^:\x00-\x1f]+):([1-9]\d*)(?:-([1-9]\d*))?", source)
        if not lines or any(p in ("", ".", "..") for p in lines[1].split("/")) or "\\" in lines[1]:
            raise ValueError("Use a repository path like src/main.py:8-12")
        path = quote(lines[1], safe="/")
        start, end = int(lines[2]), int(lines[3] or lines[2])
        content = gh("api", "--hostname", "github.com", f"repos/{repo}/contents/{path}?ref={sha}",
                     "-H", "Accept: application/vnd.github.raw+json", raw=True)
        if "\x00" in content or not start <= end <= len(content.splitlines()) or not content:
            raise ValueError("No such text range on this revision")
        anchor = f"L{start}" + (f"-L{end}" if end != start else "")
        label = safe_label(PurePosixPath(lines[1]).name)
        parts.append(f"[{label} {anchor}]({base}/blob/{sha}/{path}#{anchor})")
    return " · ".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?", help="GitHub.com PR URL, defaults to the current branch")
    parser.add_argument("--expect", help="Require this full tested commit SHA")
    parser.add_argument("--job", help="Exact GitHub Actions check name")
    parser.add_argument("--list-jobs", action="store_true", help="Inspect available check names")
    parser.add_argument("--source", help="One source or test location, e.g. src/a.py:4-8")
    args = parser.parse_args()
    if args.url and not PR.fullmatch(args.url):
        parser.error("Supply the canonical GitHub.com pull request URL")
    try:
        pr = gh("pr", "view", *([args.url] if args.url else []),
                "--json", "url,state,isDraft,headRefOid,statusCheckRollup")
        line = render(pr, args.job, args.source, args.expect)
        print(line)
        if args.list_jobs:
            for check in pr["statusCheckRollup"]:
                if check.get("name"):
                    print(json.dumps(check["name"], ensure_ascii=True))
    except (subprocess.SubprocessError, OSError):
        parser.error("GitHub lookup unavailable. Check gh, access, PR and file. Keep local evidence labeled local.")
    except (KeyError, TypeError, UnicodeError, json.JSONDecodeError):
        parser.error("Unexpected response. Check the PR, job and source manually.")
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
