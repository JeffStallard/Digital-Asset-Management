#!/usr/bin/env python3
"""Collect public repository metrics and retain one daily observation for 90 days."""
import argparse
import datetime as dt
import json
import os
import pathlib
import statistics
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "JeffStallard"
API = "https://api.github.com"


def api(path, **params):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "documentation-reporting"}
    token = os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=40) as response:
        return json.load(response)


def pages(path, key=None, **params):
    page = 1
    while True:
        data = api(path, per_page=100, page=page, **params)
        rows = data[key] if key else data
        yield from rows
        if len(rows) < 100:
            return
        page += 1


def utc(value):
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def run_summary(run):
    if not run:
        return None
    return {"status": run["status"], "conclusion": run["conclusion"], "created_at": run["created_at"],
            "url": run["html_url"], "branch": run["head_branch"]}


def issue_metrics(issues, qa_issue, now, since):
    issues = [i for i in issues if "pull_request" not in i and i["number"] != qa_issue]
    opened = [i for i in issues if i["state"] == "open"]
    ages = [(now - utc(i["created_at"])).total_seconds() / 86400 for i in opened]
    return {"open": len(opened),
            "closed_last_30_days": sum(i["state"] == "closed" and bool(i["closed_at"]) and utc(i["closed_at"]) >= since for i in issues),
            "older_than_30_days": sum(age >= 30 for age in ages),
            "median_open_age_days": round(statistics.median(ages), 1) if ages else None}


def collect(project, now):
    repo = "/repos/" + OWNER + "/" + project["name"]
    meta = api(repo)
    if meta["private"]:
        raise ValueError("Refusing to publish metrics from a private repository")
    since = now - dt.timedelta(days=30)
    issues = issue_metrics(pages(repo + "/issues", state="all"), project["qaIssue"], now, since)
    prs = list(pages(repo + "/pulls", state="all"))
    branch = meta["default_branch"]
    tree = api(repo + "/git/trees/" + urllib.parse.quote(branch, safe=""), recursive=1)
    if tree["truncated"]:
        raise ValueError("Repository tree is truncated; documentation counts would be incomplete")
    docs = sum(item["type"] == "blob" and item["path"].lower().endswith((".md", ".mdx"))
               and any(item["path"].startswith(root + "/") for root in project["docs"])
               for item in tree["tree"])
    qa = None
    if project["qaIssue"] is not None:
        log = api(repo + "/issues/" + str(project["qaIssue"]))
        runs = api(repo + "/actions/workflows/" + project["qaWorkflow"] + "/runs", per_page=1)["workflow_runs"]
        qa = {"review_pending": log["state"] == "open", "review_log_url": log["html_url"],
              "latest_run": run_summary(runs[0] if runs else None)}
    publishing = None
    if project["publishWorkflow"]:
        path = repo + "/actions/workflows/" + project["publishWorkflow"] + "/runs"
        recent = list(pages(path, "workflow_runs", branch=branch, created=">=" + since.strftime("%Y-%m-%d")))
        # PR validation runs are not production deployments.
        recent = [r for r in recent if r["event"] in ("push", "workflow_dispatch")
                  and utc(r["created_at"]) >= since]
        completed = [r for r in recent if r["status"] == "completed"]
        latest = next((r for r in pages(path, "workflow_runs", branch=branch)
                       if r["event"] in ("push", "workflow_dispatch")), None)
        publishing = {"latest_run": run_summary(latest), "completed_last_30_days": len(completed),
                      "successful_last_30_days": sum(r["conclusion"] == "success" for r in completed)}
    return {"name": project["name"], "url": meta["html_url"], "documentation_files": docs,
            "issues": issues,
            "pull_requests": {"open": sum(p["state"] == "open" for p in prs),
                              "merged_last_30_days": sum(bool(p["merged_at"]) and utc(p["merged_at"]) >= since for p in prs)},
            "qa": qa, "publishing": publishing}


def merge_history(previous, snapshot):
    day = snapshot["generated_at"][:10]
    cutoff = (utc(snapshot["generated_at"]).date() - dt.timedelta(days=89)).isoformat()
    history = {s["generated_at"][:10]: s for s in previous if cutoff <= s["generated_at"][:10] < day}
    history[day] = snapshot
    return [history[key] for key in sorted(history)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    args = parser.parse_args()
    config = json.loads((ROOT / "reporting/repositories.json").read_text())
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    snapshot = {"generated_at": now.isoformat().replace("+00:00", "Z"),
                "repositories": [collect(project, now) for project in config["repositories"]]}
    previous = json.loads(args.output.read_text()) if args.output.exists() else {"history": []}
    if previous.get("schema_version", 1) != 1:
        raise ValueError("Unexpected reporting schema")
    payload = {"schema_version": 1, "latest": snapshot, "history": merge_history(previous["history"], snapshot)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("Collected metrics for", len(snapshot["repositories"]), "public repositories")


if __name__ == "__main__":
    main()
