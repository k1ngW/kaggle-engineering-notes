#!/usr/bin/env python
"""Knowledge archive validator and index builder.

Usage:
  python knowledge/tools/kb.py validate
  python knowledge/tools/kb.py build

Pure text processing, standard library + PyYAML only. No model compute.
"""
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
GROUPS = [
    ("lessons", "lesson", "L", 3),
    ("cases", "case", "C", 3),
    ("playbooks", "playbook", "P", 2),
    ("anatomy", "anatomy", "E", 3),
]
REQ_COMMON = ["id", "type", "title", "status", "created", "updated", "tags", "summary"]
REQ_EXTRA = {
    "lesson": ["category", "confidence", "competitions", "claim", "applies_when",
               "not_applies_when", "evidence", "decision"],
    "case": ["competitions", "outcome", "lessons"],
    "playbook": ["trigger", "scope", "lessons"],
    "anatomy": ["notebook", "source", "readability", "entrypoint",
                "pipeline_steps", "practice_tasks", "lessons"],
}
ALLOWED_STATUS = {
    "lesson": {"verified", "falsified", "open", "retired"},
    "case": {"reviewed", "draft"},
    "playbook": {"active", "draft", "retired"},
    "anatomy": {"analyzed", "draft", "stale"},
}
ALLOWED_CATEGORY = {"method", "validation", "engineering", "strategy", "workflow", "meta"}
ALLOWED_CONFIDENCE = {"high", "medium", "low"}


def load_meta(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError("missing YAML front matter start")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError("missing YAML front matter end")
    meta = yaml.safe_load(parts[1])
    if not isinstance(meta, dict):
        raise ValueError("front matter is not a mapping")
    return meta


def norm_date(value):
    if isinstance(value, date):
        return value.isoformat()
    return str(value)


def validate():
    entries = {}
    errors = []
    warnings = []
    for folder, etype, prefix, width in GROUPS:
        d = ROOT / folder
        for path in sorted(d.glob("*.md")):
            rel = path.relative_to(ROOT).as_posix()
            try:
                meta = load_meta(path)
            except Exception as exc:
                errors.append(f"{rel}: {exc}")
                continue
            for key in REQ_COMMON + REQ_EXTRA.get(etype, []):
                if key not in meta or meta[key] in (None, "", []):
                    errors.append(f"{rel}: missing required field '{key}'")
            eid = str(meta.get("id", ""))
            if not re.fullmatch(prefix + r"\d{" + str(width) + r"}", eid):
                errors.append(f"{rel}: id '{eid}' must match {prefix}{'0' * width} pattern")
            if eid in entries:
                errors.append(f"{rel}: duplicate id {eid}")
            if meta.get("type") != etype:
                errors.append(f"{rel}: type should be '{etype}', got '{meta.get('type')}'")
            if meta.get("status") not in ALLOWED_STATUS.get(etype, set()):
                errors.append(f"{rel}: invalid status {meta.get('status')!r} for {etype}")
            for dkey in ("created", "updated"):
                if dkey in meta:
                    try:
                        date.fromisoformat(norm_date(meta[dkey]))
                    except Exception:
                        errors.append(f"{rel}: {dkey} is not YYYY-MM-DD")
            if not isinstance(meta.get("tags"), list):
                errors.append(f"{rel}: tags must be a list")
            if etype == "lesson":
                if meta.get("category") not in ALLOWED_CATEGORY:
                    errors.append(f"{rel}: invalid category {meta.get('category')!r}")
                if meta.get("confidence") not in ALLOWED_CONFIDENCE:
                    errors.append(f"{rel}: invalid confidence {meta.get('confidence')!r}")
                ev = meta.get("evidence")
                if not isinstance(ev, list) or not ev or not all(isinstance(x, str) and x.strip() for x in ev):
                    errors.append(f"{rel}: evidence must be a non-empty list of strings")
                if str(meta.get("not_applies_when", "")).strip() in ("", "无"):
                    errors.append(f"{rel}: not_applies_when must state real limits")
                if not isinstance(meta.get("competitions"), list):
                    errors.append(f"{rel}: competitions must be a list")
            if etype in ("case", "playbook", "anatomy"):
                if not isinstance(meta.get("lessons"), list) or not meta.get("lessons"):
                    errors.append(f"{rel}: lessons must be a non-empty list")
            if etype == "anatomy":
                for lkey in ("pipeline_steps", "practice_tasks"):
                    if not isinstance(meta.get(lkey), list) or not meta.get(lkey):
                        errors.append(f"{rel}: {lkey} must be a non-empty list")
            entries[eid] = {"meta": meta, "rel": rel, "type": etype}
    for eid, item in entries.items():
        meta = item["meta"]
        refs = []
        if isinstance(meta.get("related"), list):
            refs += [str(x) for x in meta["related"]]
        if isinstance(meta.get("lessons"), list):
            refs += [str(x) for x in meta["lessons"]]
        if isinstance(meta.get("related_playbooks"), list):
            refs += [str(x) for x in meta["related_playbooks"]]
        for ref in refs:
            if ref not in entries:
                errors.append(f"{item['rel']}: unknown reference {ref}")
    return entries, errors, warnings


def cell(value):
    text = " ".join(str(value).split())
    return text.replace("|", "\\|")


def truncate(text, n=90):
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[: n - 1] + "…"


def id_link(eid, item):
    return f"[{eid}]({item['rel']})"


def build(entries):
    lines = []
    lines.append("# 经验库索引（自动生成，请勿手改）")
    lines.append("")
    lines.append("> 由 knowledge/tools/kb.py build 生成；时间 " + datetime.now().strftime("%Y-%m-%d %H:%M") + "（本机时区）。")
    counts = {k: sum(1 for v in entries.values() if v["type"] == k) for k in ("lesson", "case", "playbook", "anatomy")}
    lines.append(f"> 条目：lessons {counts['lesson']} / cases {counts['case']} / playbooks {counts['playbook']} / anatomy {counts['anatomy']}。")
    lines.append("")
    lines.append("## Lessons（原子教训）")
    lines.append("")
    lines.append("| ID | 标题 | 状态 / 置信度 | 类别 | 标签 | 摘要 |")
    lines.append("|---|---|---|---|---|---|")
    for eid, item in sorted(entries.items()):
        if item["type"] != "lesson":
            continue
        m = item["meta"]
        lines.append("| {id} | {title} | {status} / {conf} | {cat} | {tags} | {summary} |".format(
            id=id_link(eid, item), title=cell(m.get("title")), status=cell(m.get("status")),
            conf=cell(m.get("confidence")), cat=cell(m.get("category")),
            tags=cell(", ".join(m.get("tags") or [])), summary=cell(truncate(m.get("summary"), 100))))
    lines.append("")
    lines.append("## Cases（复盘）")
    lines.append("")
    lines.append("| ID | 标题 | 状态 | 更新 | 教训 | 结果 |")
    lines.append("|---|---|---|---|---|---|")
    for eid, item in sorted(entries.items()):
        if item["type"] != "case":
            continue
        m = item["meta"]
        lines.append("| {id} | {title} | {status} | {updated} | {lessons} | {outcome} |".format(
            id=id_link(eid, item), title=cell(m.get("title")), status=cell(m.get("status")),
            updated=cell(norm_date(m.get("updated"))),
            lessons=cell(", ".join(str(x) for x in (m.get("lessons") or []))),
            outcome=cell(truncate(m.get("outcome"), 100))))
    lines.append("")
    lines.append("## Playbooks（流程）")
    lines.append("")
    lines.append("| ID | 标题 | 状态 | 触发 | 教训 |")
    lines.append("|---|---|---|---|---|")
    for eid, item in sorted(entries.items()):
        if item["type"] != "playbook":
            continue
        m = item["meta"]
        lines.append("| {id} | {title} | {status} | {trigger} | {lessons} |".format(
            id=id_link(eid, item), title=cell(m.get("title")), status=cell(m.get("status")),
            trigger=cell(truncate(m.get("trigger"), 100)),
            lessons=cell(", ".join(str(x) for x in (m.get("lessons") or [])))))
    lines.append("")
    lines.append("## Anatomy（工程解构）")
    lines.append("")
    lines.append("| ID | 标题 | 状态 | Notebook | 入口 | 摘要 |")
    lines.append("|---|---|---|---|---|---|")
    for eid, item in sorted(entries.items()):
        if item["type"] != "anatomy":
            continue
        m = item["meta"]
        lines.append("| {id} | {title} | {status} | {nb} | {entry} | {summary} |".format(
            id=id_link(eid, item), title=cell(m.get("title")), status=cell(m.get("status")),
            nb=cell(truncate(m.get("notebook"), 60)), entry=cell(truncate(m.get("entrypoint"), 60)),
            summary=cell(truncate(m.get("summary"), 100))))
    lines.append("")
    lines.append("## 待验证问题")
    lines.append("")
    oq = ROOT / "open_questions.md"
    if oq.exists():
        lines.append("见 [open_questions.md](open_questions.md)。")
    else:
        lines.append("（暂无）")
    (ROOT / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    payload = {"generated": datetime.now().isoformat(timespec="seconds"), "entries": []}
    for eid, item in sorted(entries.items()):
        m = dict(item["meta"])
        for dkey in ("created", "updated"):
            if dkey in m:
                m[dkey] = norm_date(m[dkey])
        payload["entries"].append({"id": eid, "type": item["type"], "file": item["rel"], "meta": m})
    (ROOT / "index.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "validate"
    entries, errors, warnings = validate()
    if cmd == "validate":
        print(f"entries: {len(entries)}")
        for w in warnings:
            print("WARN:", w)
        for e in errors:
            print("ERROR:", e)
        print("OK" if not errors else f"FAILED ({len(errors)} errors)")
        return 1 if errors else 0
    if cmd == "build":
        if errors:
            for e in errors:
                print("ERROR:", e)
            print("build aborted: fix validation errors first")
            return 1
        build(entries)
        print(f"entries: {len(entries)}; wrote index.md + index.json")
        return 0
    print("usage: kb.py validate | build")
    return 2


if __name__ == "__main__":
    sys.exit(main())
