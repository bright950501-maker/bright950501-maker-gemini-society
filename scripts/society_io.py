#!/usr/bin/env python3
"""Lightweight, zero-dependency JSON state, Git sync & DECISIONS.md helper for Gemini Society.

Prevents LLM JSON truncation/corruption, validates schema + source_refs before writing,
renders DECISIONS.md, retrieves compact context, and optionally commits/pushes to Git.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
from datetime import datetime, timezone

ROOT = pathlib.Path("/home/antigravity")
VALID_MEMBERS = {
    "atlas", "sage", "raven", "echo", "nova", "mira", "orion", "pixel", "sentinel"
}
VALID_EPISTEMIC = {"verified_fact", "hypothesis", "opinion", "unresolved_question"}


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_json(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: pathlib.Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def run_git(args: list[str], check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args],
        cwd=str(ROOT),
        text=True,
        capture_output=True,
        check=check,
    )


def has_git_remote(remote: str = "origin") -> bool:
    if not (ROOT / ".git").exists():
        return False
    res = run_git(["remote"])
    return remote in res.stdout.split()


def git_push_changes(commit_msg: str) -> None:
    if not (ROOT / ".git").exists():
        print("WARN: .git not initialized; skipping git commit/push.", file=sys.stderr)
        return
    run_git(["add", "-A"], check=True)
    status = run_git(["status", "--porcelain"])
    if not status.stdout.strip():
        print("No git changes to commit.")
        return
    run_git(["commit", "-m", commit_msg], check=True)
    print(f"Committed changes: {commit_msg}")
    if has_git_remote("origin"):
        branch = run_git(["rev-parse", "--abbrev-ref", "HEAD"]).stdout.strip() or "main"
        res = run_git(["push", "-u", "origin", branch])
        if res.returncode != 0:
            print(f"WARN: git push failed:\n{res.stderr.strip()}", file=sys.stderr)
        else:
            print(f"Pushed to origin/{branch}")
    else:
        print("INFO: remote 'origin' not configured yet; committed locally only.")


def render_decisions_md() -> None:
    cmem = load_json(ROOT / "society/collective-memory.json")
    ptrack = load_json(ROOT / ".agents/state/pilot-tracker.json")

    lines = [
        "# Gemini Society 決議與試辦戰情表（DECISIONS）",
        "",
        f"> 自動產生於 `{now_iso()}`（由 `scripts/society_io.py` 維護，請勿手動破壞格式）",
        "",
        "## 一、正式決議與制度里程碑（`society/collective-memory.json`）",
        "",
        "| 編號 | 日期 | 類型 | 主題與結論摘要 | 少數意見（`minority_views`） | 創始人驗收欄 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    for e in reversed(cmem.get("entries", [])):
        eid = e.get("id", "")
        date_str = str(e.get("created_at", ""))[:10]
        etype = e.get("type", "")
        title = str(e.get("title", "")).replace("|", "\\|").replace("\n", " ")
        summary = str(e.get("summary", "")).replace("|", "\\|").replace("\n", " ")
        mviews = e.get("minority_views", [])
        mview_str = "；".join(str(v).replace("|", "\\|").replace("\n", " ") for v in mviews) if mviews else "無"
        acceptance = e.get("founder_acceptance") or "待創始人驗收"
        lines.append(f"| `{eid}` | {date_str} | `{etype}` | **{title}**：{summary} | {mview_str} | {acceptance} |")

    lines.extend([
        "",
        "## 二、`dynamic-council` 試辦實戰紀錄（`.agents/state/pilot-tracker.json`）",
        "",
        "| 場次 ID | 日期 | 主題 | 參與成員（模型） | 結論與觀察摘要 | 創始人驗收（勝／平／敗，原因） |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])

    for r in reversed(ptrack.get("runs", [])):
        rid = r.get("run_id", "")
        date_str = str(r.get("recorded_at", ""))[:10]
        topic = str(r.get("topic", "")).replace("|", "\\|").replace("\n", " ")
        models = r.get("models_used", {})
        p_str = ", ".join(f"{k}({v})" for k, v in models.items()) if models else ", ".join(r.get("participants", []))
        notes = str(r.get("notes", "")).replace("|", "\\|").replace("\n", " ")
        verdict = r.get("founder_verdict") or "待創始人填寫：[勝／平／敗，原因：____]"
        lines.append(f"| `{rid}` | {date_str} | {topic} | {p_str} | {notes} | {verdict} |")

    out_path = ROOT / "DECISIONS.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def check_workspace() -> int:
    json_files = sorted(
        list(ROOT.glob(".agents/state/*.json"))
        + list(ROOT.glob(".agents/state/boards/*.json"))
        + list(ROOT.glob("society/*.json"))
        + list(ROOT.glob("members/*/*.json"))
        + list(ROOT.glob("discussions/*.json"))
        + list(ROOT.glob("proposals/*.json"))
        + list(ROOT.glob("votes/*.json"))
        + list(ROOT.glob("research/*.json"))
        + list(ROOT.glob("reports/*.json"))
    )
    errors = []
    for jf in json_files:
        try:
            load_json(jf)
        except Exception as exc:
            errors.append(f"{jf}: invalid JSON ({exc})")

    for m in sorted(VALID_MEMBERS):
        for req in [
            ROOT / ".agents/agents" / f"{m}.md",
            ROOT / "members" / m / "profile.md",
            ROOT / "members" / m / "memory.json",
            ROOT / "members" / m / "stances.json",
        ]:
            if not req.exists():
                errors.append(f"Missing required member file: {req}")

    if errors:
        print("INTEGRITY CHECK FAILED:", file=sys.stderr)
        for err in errors:
            print(f" - {err}", file=sys.stderr)
        return 1

    render_decisions_md()
    print(f"INTEGRITY CHECK PASSED: {len(VALID_MEMBERS)} members, {len(json_files)} JSON files valid. DECISIONS.md rendered.")
    return 0


def cmd_context(tags: list[str], limit: int) -> int:
    if (ROOT / ".git").exists() and has_git_remote("origin"):
        res = run_git(["pull", "--rebase"])
        if res.returncode != 0:
            print(f"WARN: git pull --rebase failed: {res.stderr.strip()}", file=sys.stderr)
        else:
            print("Git synced (pull --rebase).")

    cmem = load_json(ROOT / "society/collective-memory.json")
    ptrack = load_json(ROOT / ".agents/state/pilot-tracker.json")

    entries = cmem.get("entries", [])
    recent_cmem = entries[-limit:] if limit > 0 else entries
    tag_set = {t.lower() for t in tags}
    matched_cmem = []
    if tag_set:
        for e in entries:
            if e in recent_cmem:
                continue
            haystack = " ".join([
                str(e.get("title", "")),
                str(e.get("summary", "")),
                str(e.get("type", "")),
            ]).lower()
            if any(t in haystack for t in tag_set):
                matched_cmem.append(e)

    runs = ptrack.get("runs", [])
    recent_runs = runs[-limit:] if limit > 0 else runs

    print("=== GEMINI SOCIETY COMPACT CONTEXT ===")
    print(f"[Recent Collective Decisions (last {len(recent_cmem)})]")
    for e in recent_cmem:
        print(f"- {e.get('id')} ({str(e.get('created_at',''))[:10]}): {e.get('title')} -> {e.get('summary')}")
    if matched_cmem:
        print(f"\n[Tag-Matched Historical Decisions ({', '.join(tags)})]")
        for e in matched_cmem:
            print(f"- {e.get('id')} ({str(e.get('created_at',''))[:10]}): {e.get('title')} -> {e.get('summary')}")
    print(f"\n[Recent Pilot Runs (last {len(recent_runs)})]")
    for r in recent_runs:
        print(f"- {r.get('run_id')} ({str(r.get('recorded_at',''))[:10]}): {r.get('topic')} | Notes: {r.get('notes')}")
    return 0


def append_memory(member: str, entry: dict) -> int:
    if member not in VALID_MEMBERS:
        raise ValueError(f"Unknown member: {member}")
    if entry.get("epistemic_status") not in VALID_EPISTEMIC:
        raise ValueError(f"Invalid epistemic_status: {entry.get('epistemic_status')}")
    for key in ("id", "category", "summary", "source_refs"):
        if not entry.get(key):
            raise ValueError(f"Missing required field '{key}' in memory entry")
    entry.setdefault("created_at", now_iso())

    mpath = ROOT / "members" / member / "memory.json"
    doc = load_json(mpath)
    existing_ids = {e.get("id") for e in doc.get("entries", [])}
    if entry["id"] in existing_ids:
        raise ValueError(f"Duplicate memory id: {entry['id']}")
    doc["updated_at"] = now_iso()
    doc["entries"].append(entry)
    save_json(mpath, doc)
    print(f"Appended {entry['id']} to {mpath}")
    return 0


def append_pilot_run(run_entry: dict) -> int:
    for key in ("run_id", "topic", "participants", "models_used", "total_subagent_calls"):
        if key not in run_entry:
            raise ValueError(f"Missing required pilot run field: {key}")
    run_entry.setdefault("recorded_at", now_iso())

    ppath = ROOT / ".agents/state/pilot-tracker.json"
    doc = load_json(ppath)
    existing_ids = {r.get("run_id") for r in doc.get("runs", [])}
    if run_entry["run_id"] in existing_ids:
        raise ValueError(f"Duplicate run_id: {run_entry['run_id']}")
    doc["updated_at"] = now_iso()
    doc["runs"].append(run_entry)
    save_json(ppath, doc)
    print(f"Recorded pilot run {run_entry['run_id']} ({len(doc['runs'])}/{doc.get('target_runs_max', 5)})")
    return 0


def append_decision(entry: dict) -> int:
    for key in ("id", "type", "title", "summary", "epistemic_status", "source_refs"):
        if not entry.get(key):
            raise ValueError(f"Missing required decision field: {key}")
    if entry["epistemic_status"] not in VALID_EPISTEMIC:
        raise ValueError(f"Invalid epistemic_status: {entry['epistemic_status']}")
    entry.setdefault("created_at", now_iso())
    entry.setdefault("status", "active")
    entry.setdefault("minority_views", [])
    entry.setdefault("participants", [])

    cpath = ROOT / "society/collective-memory.json"
    doc = load_json(cpath)
    existing_ids = {e.get("id") for e in doc.get("entries", [])}
    if entry["id"] in existing_ids:
        raise ValueError(f"Duplicate decision id: {entry['id']}")
    doc["updated_at"] = now_iso()
    doc["entries"].append(entry)
    save_json(cpath, doc)
    print(f"Appended decision {entry['id']} to {cpath}")
    return 0


def parse_stdin_json() -> dict:
    raw = sys.stdin.read().strip()
    if raw.startswith("```"):
        lines = raw.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        raw = "\n".join(lines).strip()
    return json.loads(raw)


def main() -> int:
    parser = argparse.ArgumentParser(description="Gemini Society safe JSON & Git I/O helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check", help="Validate all JSON files, render DECISIONS.md, and optionally push")
    p_chk.add_argument("--push", action="store_true", help="Git add, commit, and push after check passes")
    p_chk.add_argument("--message", default="chore(society): sync validated records", help="Commit message")

    p_ctx = sub.add_parser("context", help="Git pull --rebase and print recent + tag-matched decisions")
    p_ctx.add_argument("--tag", action="append", default=[], help="Optional keyword/tag to match historical decisions")
    p_ctx.add_argument("--limit", type=int, default=3, help="Number of recent records to show (default: 3)")

    p_mem = sub.add_parser("append-memory", help="Safely append a memory entry JSON from stdin")
    p_mem.add_argument("--member", required=True, choices=sorted(VALID_MEMBERS))
    p_mem.add_argument("--push", action="store_true", help="Validate, render DECISIONS.md, commit, and push")

    p_pil = sub.add_parser("append-pilot", help="Safely append a dynamic-council pilot run JSON from stdin")
    p_pil.add_argument("--push", action="store_true", help="Validate, render DECISIONS.md, commit, and push")

    p_dec = sub.add_parser("append-decision", help="Safely append a collective decision JSON from stdin")
    p_dec.add_argument("--push", action="store_true", help="Validate, render DECISIONS.md, commit, and push")

    args = parser.parse_args()
    if args.cmd == "check":
        rc = check_workspace()
        if rc == 0 and args.push:
            git_push_changes(args.message)
        return rc
    if args.cmd == "context":
        return cmd_context(args.tag, args.limit)
    if args.cmd == "append-memory":
        rc = append_memory(args.member, parse_stdin_json())
        if rc == 0 and check_workspace() == 0 and args.push:
            git_push_changes(f"chore(memory): update {args.member} memory")
        return rc
    if args.cmd == "append-pilot":
        payload = parse_stdin_json()
        rc = append_pilot_run(payload)
        if rc == 0 and check_workspace() == 0 and args.push:
            git_push_changes(f"chore(pilot): record {payload.get('run_id')}")
        return rc
    if args.cmd == "append-decision":
        payload = parse_stdin_json()
        rc = append_decision(payload)
        if rc == 0 and check_workspace() == 0 and args.push:
            git_push_changes(f"chore(decision): record {payload.get('id')}")
        return rc
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
