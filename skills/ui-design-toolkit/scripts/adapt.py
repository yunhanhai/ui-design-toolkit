"""Keep a small, local project profile for repeated UI work.

The optional profile stores outcomes, focuses, timestamps and a skill fingerprint
outside the repository. Hosts can share it without sharing conversation data.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


SKILL_NAME = "ui-design-toolkit"
STATE_VERSION = 1
WINDOW = 6
RECOVERY_STREAK = 3
OUTCOMES = ("success", "partial", "blocked")

FOCUS_RULES = {
    "accessibility": (
        "复核键盘、名称/状态、对比度和动态反馈",
        "references/audit.md",
    ),
    "responsive": (
        "用代表性宽度检查布局重排、输入方式和安全区",
        "references/visual-direction.md",
    ),
    "interaction": (
        "验证加载、错误、重试、焦点和快速重复操作",
        "references/implementation.md",
    ),
    "visual": (
        "先读取现有令牌和视觉方向，再检查层级、密度和字体",
        "references/visual-direction.md",
    ),
    "components": (
        "优先复用项目原语，并核对组件 API 和状态变体",
        "references/library/components.md",
    ),
    "verification": (
        "在真实入口复跑主流程，并记录仍未验证的条件",
        "references/audit.md",
    ),
    "performance": (
        "检查动画、请求竞态和重复渲染，保留可观察的验证证据",
        "references/implementation.md",
    ),
}

ALIASES = {
    "a11y": "accessibility",
    "access": "accessibility",
    "无障碍": "accessibility",
    "响应式": "responsive",
    "交互": "interaction",
    "视觉": "visual",
    "组件": "components",
    "验收": "verification",
    "性能": "performance",
}


def _state_root() -> Path:
    override = os.environ.get("AGENT_SKILL_STATE_DIR")
    if override:
        return Path(override).expanduser()
    if os.name == "nt":
        root = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    else:
        root = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(root) / "agent-skills"


def project_path(value: str | os.PathLike[str]) -> Path:
    path = Path(value).expanduser().resolve()
    if not path.is_dir():
        raise ValueError(f"项目目录不存在或不是目录：{path}")
    return path


def project_id(project: Path) -> str:
    identity = project_identity(project)
    return hashlib.sha256(identity.encode("utf-8")).hexdigest()


def project_identity(project: Path) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(project), "remote", "get-url", "origin"],
            check=False,
            capture_output=True,
            encoding="utf-8",
            timeout=3,
        )
    except (OSError, subprocess.TimeoutExpired):
        result = None
    if result is not None and result.returncode == 0 and result.stdout.strip():
        return f"remote:{result.stdout.strip()}"
    return f"path:{project.resolve()}"


def state_path(project: str | os.PathLike[str]) -> Path:
    path = project_path(project)
    return _state_root() / SKILL_NAME / "projects" / f"{project_id(path)}.jsonl"


def _normalise_focus(values: Iterable[str]) -> list[str]:
    result: list[str] = []
    for value in values:
        for raw in value.split(","):
            item = raw.strip().casefold()
            item = ALIASES.get(item, item)
            if not item:
                continue
            if item not in FOCUS_RULES:
                choices = ", ".join(FOCUS_RULES)
                raise ValueError(f"未知 focus：{raw.strip()}；可选值：{choices}")
            if item not in result:
                result.append(item)
    if not result:
        raise ValueError("至少提供一个 --focus")
    return result


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def skill_version() -> str:
    """Identify installed content, including copied skills without Git metadata."""
    root = Path(__file__).resolve().parents[1]
    files = [root / "SKILL.md"]
    for directory, pattern in (("scripts", "*.py"), ("references", "*.md"), ("data", "*.json"), ("agents", "*.yaml")):
        files.extend(sorted((root / directory).rglob(pattern)))
    digest = hashlib.sha256()
    for file in files:
        if file.is_file() and not file.is_symlink():
            digest.update(file.relative_to(root).as_posix().encode() + b"\0")
            digest.update(file.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return digest.hexdigest()[:12]


def record_feedback(
    project: str | os.PathLike[str],
    focuses: Iterable[str],
    outcome: str,
    *,
    recorded_at: str | None = None,
) -> dict:
    path = project_path(project)
    if outcome not in OUTCOMES:
        raise ValueError(f"未知 outcome：{outcome}；可选值：{', '.join(OUTCOMES)}")
    focus = _normalise_focus(focuses)
    log = state_path(path)
    log.parent.mkdir(parents=True, exist_ok=True)
    event = {
        "version": STATE_VERSION,
        "skill": SKILL_NAME,
        "skill_version": skill_version(),
        "recorded_at": recorded_at or _utc_now(),
        "focus": focus,
        "outcome": outcome,
    }
    with log.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n")
    return {"status": "recorded", "event": event, "state_file": str(log)}


def _read_events(log: Path) -> tuple[list[dict], int]:
    if not log.is_file():
        return [], 0
    events: list[dict] = []
    ignored = 0
    for line in log.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            ignored += 1
            continue
        if not isinstance(event, dict) or not isinstance(event.get("focus"), list):
            ignored += 1
            continue
        if (event.get("outcome") not in OUTCOMES or event.get("skill", SKILL_NAME) != SKILL_NAME
                or not event["focus"] or not all(isinstance(f, str) and f in FOCUS_RULES for f in event["focus"])):
            ignored += 1
            continue
        version = event.get("skill_version", "legacy")
        if not isinstance(version, str) or not version.isascii() or not version.isalnum() or len(version) > 32:
            ignored += 1
            continue
        events.append(event)
    return events, ignored


def build_profile(project: str | os.PathLike[str]) -> dict:
    path = project_path(project)
    log = state_path(path)
    events, ignored = _read_events(log)
    stats = {focus: [] for focus in FOCUS_RULES}
    versions = {}
    for event in events:
        outcome = event["outcome"]
        version = event.get("skill_version", "legacy")
        counts = versions.setdefault(version, {**dict.fromkeys(OUTCOMES, 0), "by_focus": {}})
        counts[outcome] += 1  # One task can cover several focuses.
        for focus in dict.fromkeys(event["focus"]):
            stats[focus].append(outcome)
            counts["by_focus"].setdefault(focus, dict.fromkeys(OUTCOMES, 0))[outcome] += 1

    priorities = []
    stable = []
    for focus, history in stats.items():
        if not history:
            continue
        streak = 0
        recent = []
        for outcome in history:
            streak = streak + 1 if outcome == "success" else 0
            recent.append(outcome)
            if streak >= RECOVERY_STREAK:
                recent.clear()  # A later regression starts a new incident.
            elif len(recent) > WINDOW:
                recent.pop(0)
        weights = {"success": 0, "partial": 2, "blocked": 4}
        score = sum(weights[value] * (WINDOW - age) for age, value in enumerate(reversed(recent)))
        row = {
            "focus": focus, "events": len(history),
            **{value: history.count(value) for value in OUTCOMES},
            "success_streak": streak,
            "recent_partial": recent.count("partial"),
            "recent_blocked": recent.count("blocked"),
            "repeated": recent.count("partial") + recent.count("blocked") >= 2,
            "priority": round(score / WINDOW, 2),
            "next_step": FOCUS_RULES[focus][0],
            "reference": FOCUS_RULES[focus][1],
        }
        if score:
            priorities.append(row)
        elif streak >= 2:
            stable.append(row)
    priorities.sort(key=lambda item: (-item["priority"], -item["repeated"], item["focus"]))
    stable.sort(key=lambda item: (-item["success_streak"], item["focus"]))
    return {
        "version": STATE_VERSION,
        "skill": SKILL_NAME,
        "project": str(path),
        "state_file": str(log),
        "events": len(events),
        "ignored_lines": ignored,
        "versions": [{"skill_version": key, **counts} for key, counts in versions.items()],
        "priorities": priorities[:3],
        "stable": stable[:3],
    }


def format_profile(profile: dict) -> str:
    lines = [
        "# UI Design Toolkit project profile",
        f"项目：{profile['project']}",
        f"已记录任务：{profile['events']}",
        "",
    ]
    if profile["ignored_lines"]:
        lines.append(f"忽略了 {profile['ignored_lines']} 行无效记录，请先检查档案。")
    if not profile["events"]:
        lines.append("还没有本地反馈。完成一次有明确证据的任务后，再记录 focus 和 outcome。")
        return "\n".join(lines)
    lines.append("## 下一步优先关注")
    if profile["priorities"]:
        for item in profile["priorities"]:
            lines.append(
                f"- **{item['focus']}** {'重复出现' if item['repeated'] else '近期'}"
                f" {item['recent_blocked']} 次受阻，{item['recent_partial']} 次部分完成。"
                f" {item['next_step']}。阅读 `{item['reference']}`。"
            )
    else:
        lines.append("目前没有重复的部分完成或受阻信号，继续按任务证据验证。")
    if profile["stable"]:
        lines.extend(["", "## 已稳定信号"])
        for item in profile["stable"]:
            lines.append(f"- **{item['focus']}**：连续记录 {item['success_streak']} 次成功，仍需按当前任务复核。")
    if len(profile["versions"]) > 1:
        lines.extend(["", "## 各版本记录（成功 / 部分完成 / 受阻）"])
        for row in profile["versions"]:
            lines.append(f"- {row['skill_version']}  {row['success']} / {row['partial']} / {row['blocked']}")
    lines.extend(["", "这份档案只来自本机显式记录，不替代源码、项目规则或实际验收。"])
    return "\n".join(lines)


def clear_feedback(project: str | os.PathLike[str]) -> dict:
    log = state_path(project)
    if not log.exists():
        return {"status": "not-found", "state_file": str(log)}
    log.unlink()
    return {"status": "cleared", "state_file": str(log)}


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="维护 UI Design Toolkit 的本地项目自适应档案")
    sub = parser.add_subparsers(dest="command", required=True)

    record = sub.add_parser("record", help="记录一次有证据的任务结果")
    record.add_argument("--project", default=".")
    record.add_argument("--focus", action="append", required=True, help="可重复或用逗号分隔")
    record.add_argument("--outcome", choices=OUTCOMES, required=True)

    profile = sub.add_parser("profile", help="输出当前项目的针对性建议")
    profile.add_argument("--project", default=".")
    profile.add_argument("--json", action="store_true", dest="as_json")

    clear = sub.add_parser("clear", help="删除当前项目的本地档案")
    clear.add_argument("--project", default=".")
    return parser


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "record":
            print(json.dumps(record_feedback(args.project, args.focus, args.outcome), ensure_ascii=False, indent=2))
        elif args.command == "profile":
            result = build_profile(args.project)
            print(json.dumps(result, ensure_ascii=False, indent=2) if args.as_json else format_profile(result))
        else:
            print(json.dumps(clear_feedback(args.project), ensure_ascii=False, indent=2))
    except ValueError as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
