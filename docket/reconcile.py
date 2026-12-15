#!/usr/bin/env python3
"""Reconcile the saved docket with live Safenet request states."""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
REQUEST_ID = re.compile(r"0x[0-9a-f]{64}")
TERMINAL = {"RESOLVED_APPROVED", "RESOLVED_DENIED", "TIMED_OUT"}


def load(path):
    return json.loads(path.read_text())


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def read_chain(args, *command):
    return json.loads(subprocess.check_output(
        [args.arbot, "-config", args.config, *command],
        cwd=ROOT, timeout=120, text=True,
    ))


def remove_status_rows(text, ids):
    rows = re.compile(r"^\| \[?\x60(0x[0-9a-f]{64})\x60(?:\]\([^)]+\))? \|.*\n", re.M)
    text = rows.sub(lambda row: "" if row[1] in ids else row[0], text)

    def remove_detail(section):
        return "" if any(request_id.startswith(section[1]) for request_id in ids) else section[0]

    return re.sub(r"^### (0x[0-9a-f]+)…\n.*?(?=^#{1,3} |\Z)",
                  remove_detail, text, flags=re.M | re.S)


def apply(stage, corpus, docket, state, settled, opened, archived):
    notes = stage / "notes"
    site = stage / "docket"
    status = (notes / "STATUS.md").read_text()
    sections = (site / "sections.html").read_text()
    records = {record["id"]: record for record in state["requests"]}

    comparisons = []
    for request_id, info in settled.items():
        entry = records[request_id]
        short = request_id[2:14]
        arbitration = info.get("arbitration") or {}
        outcome = arbitration.get("outcome")
        if not outcome:
            raise ValueError(f"missing arbitration outcome for {request_id}")
        comparisons.append((short, entry.get("draft"), outcome))
        corpus_file = corpus / f"{request_id}.md"
        entry.update(onchainState=info["state"], docketStatus="removed: settled onchain",
                     councilOutcome=outcome, councilContext=arbitration.get("context"),
                     councilRecord=arbitration.get("record"),
                     corpusFile=f"corpus/{corpus_file.name}" if corpus_file.is_file() else None)
        if any(row["id"] == request_id for row in docket["requests"]):
            tag = r"\{\{req:" + re.escape(short) + r"\}\}"
            matches = list(re.finditer(r'<section class="group">.*?</section>', sections, re.S))
            matches = [match for match in matches if re.search(r"<h3>" + tag, match[0])]
            if len(matches) != 1:
                raise ValueError(f"expected one docket section for {short}, found {len(matches)}")
            match = matches[0]
            sections = sections[:match.start()] + sections[match.end():].lstrip("\n")
            sections = re.sub(tag, "<code>0x" + short + "…</code>", sections)
        case = notes / "cases" / short
        if case.is_dir():
            shutil.rmtree(case)

    for request_id in archived:
        records[request_id]["corpusFile"] = f"corpus/{request_id}.md"

    docket["requests"] = [row for row in docket["requests"] if row["id"] not in settled]
    status = remove_status_rows(status, settled)
    open_rows = []
    for request_id, info in opened.items():
        short = request_id[2:14]
        tx = info["proposal"]["transaction"]
        rules = info["disputedRules"]
        if any(not re.fullmatch(r"R-[0-9]+(?:\.[0-9]+)*", rule) for rule in rules):
            raise ValueError(f"unexpected disputed rule for {request_id}")
        state["requests"].append({
            "id": request_id, "short": short, "chainId": tx["chainId"], "safe": tx["safe"],
            "nonce": tx["nonce"], "disputedRules": rules, "draft": "in progress",
            "decidedBy": None, "onchainState": "FROZEN", "deadline": info["arbitration"]["deadline"],
            "docketStatus": "held: in progress (see notes/STATUS.md)",
            "councilOutcome": None, "councilContext": None, "corpusFile": None,
        })
        case = notes / "cases" / short
        case.mkdir(parents=True)
        write_json(case / "request.json", info)
        open_rows.append(f"| \x60{request_id}\x60 | {', '.join(rules) or '—'} | Newly frozen | Gather evidence. |\n")

    if open_rows:
        before, marker, after = status.partition("## Open\n")
        empty = "No cases are awaiting a draft.\n"
        header = "| Request | Rule | Where it stands | Next step |\n| --- | --- | --- | --- |\n"
        rows = "".join(open_rows)
        if marker and header in after:
            after = after.replace(empty + "\n", "", 1).replace(header, header + rows, 1)
        elif marker and empty in after:
            after = after.replace(empty, header + rows, 1)
        else:
            raise ValueError("Open section missing from STATUS.md")
        status = before + marker + after

    now = datetime.now(timezone.utc)
    local_date = now.astimezone(ZoneInfo("Asia/Kolkata")).date()
    date = local_date.isoformat()
    docket["date"] = f"{local_date.day} {local_date:%B %Y}"
    if comparisons:
        learnings = notes / "LEARNINGS.md"
        summary = "\n".join(f"- `0x{short}…` — docket: {draft or 'no draft'}. Council: {outcome}."
                            for short, draft, outcome in comparisons)
        learnings.write_text(learnings.read_text().rstrip() +
                             f"\n\n### Onchain outcomes, {date}\n\n{summary}\n")
    state["lastChecked"] = {"time": now.isoformat(timespec="seconds").replace("+00:00", "Z"),
                            "corpusBlock": load(corpus / "index.json")["block"],
                            "corpusRulings": len(list(corpus.glob("0x*.md")))}
    status, count = re.subn(r"^Last updated: .*$", f"Last updated: {date}. The docket page is "
                            "[docket/site/index.html](../docket/site/index.html).", status, count=1, flags=re.M)
    if count != 1:
        raise ValueError("STATUS.md has no update date")
    write_json(notes / "state.json", state)
    write_json(site / "docket.json", docket)
    (notes / "STATUS.md").write_text(status)
    (site / "sections.html").write_text(sections)


def install(stage, settled, opened):
    for name in ("notes/state.json", "notes/STATUS.md", "notes/LEARNINGS.md", "docket/docket.json", "docket/sections.html",
                 "docket/site/index.html"):
        shutil.copyfile(stage / name, ROOT / name)
    reports = ROOT / "docket/site/reports"
    for report in (stage / "docket/site/reports").glob("*.md"):
        shutil.copyfile(report, reports / report.name)
    for request_id in settled:
        short = request_id[2:14]
        (reports / f"{short}.md").unlink(missing_ok=True)
        case = ROOT / "notes/cases" / short
        if case.is_dir():
            shutil.rmtree(case)
    for request_id in opened:
        case = Path("notes/cases") / request_id[2:14]
        shutil.copytree(stage / case, ROOT / case)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--arbot", required=True, type=Path)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--corpus", required=True, type=Path, help="refreshed upstream corpus directory")
    parser.add_argument("--apply", action="store_true", help="apply locally after the docket builds")
    args = parser.parse_args()
    args.arbot = args.arbot.resolve()
    args.config = args.config.resolve()
    corpus = args.corpus.resolve()
    docket = load(ROOT / "docket/docket.json")
    state = load(ROOT / "notes/state.json")
    records = {record["id"]: record for record in state["requests"]}
    active = {key for key, record in records.items()
              if record["docketStatus"] == "on docket" or record["docketStatus"].startswith("held")}
    docket_ids = {row["id"] for row in docket["requests"]}
    if docket_ids != {key for key, record in records.items() if record["docketStatus"] == "on docket"}:
        raise ValueError("docket.json and state.json disagree on docket membership")
    pending = {request["requestId"] for request in read_chain(args, "pending", "-json")}
    if any(not REQUEST_ID.fullmatch(key) for key in active | pending):
        raise ValueError("invalid request ID")
    if pending & (records.keys() - active):
        raise ValueError("an archived request reappeared in pending")
    archived = {key for key, record in records.items()
                if key not in active and "corpusFile" in record and record["corpusFile"] is None
                and REQUEST_ID.fullmatch(key) and (corpus / f"{key}.md").is_file()}
    settled, opened = {}, {}
    for request_id in sorted(active ^ pending):
        time.sleep(10)
        info = read_chain(args, "info", "-json", request_id)
        if info["id"] != request_id:
            raise ValueError(f"arbot returned the wrong request for {request_id}")
        if request_id in active and info["state"] in TERMINAL:
            settled[request_id] = info
        elif request_id in pending and info["state"] == "FROZEN":
            opened[request_id] = info
        elif info["state"] not in TERMINAL | {"FROZEN"}:
            raise ValueError(f"unexpected state {info['state']} for {request_id}")

    if not (settled or opened or archived):
        print("no change")
        return

    print(f"{len(pending)} pending, {len(settled)} confirmed settled, {len(opened)} new frozen requests, {len(archived)} new corpus links")
    for request_id, info in settled.items():
        print(f"{request_id}: {info['state']}")
    if not args.apply:
        return
    with tempfile.TemporaryDirectory(dir=ROOT / ".msgboard", prefix="reconcile-") as directory:
        stage = Path(directory)
        shutil.copytree(ROOT / "notes", stage / "notes")
        shutil.copytree(ROOT / "docket", stage / "docket", ignore=shutil.ignore_patterns("site"))
        apply(stage, corpus, docket, state, settled, opened, archived)
        inputs = stage / "inputs"
        inputs.mkdir()
        (inputs / "corpus").symlink_to(corpus, target_is_directory=True)
        for row in docket["requests"]:
            short = row["id"][2:14]
            (inputs / short).symlink_to(stage / "notes/cases" / short, target_is_directory=True)
        subprocess.run([sys.executable, stage / "docket/build.py", "-m", inputs,
                        "-o", stage / "docket/site"], check=True)
        install(stage, settled, opened)


if __name__ == "__main__":
    main()
