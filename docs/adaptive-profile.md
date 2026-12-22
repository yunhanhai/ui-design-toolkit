# 项目自适应档案

`scripts/adapt.py` 为重复使用 UI Design Toolkit 的项目保留一份本机档案。它根据明确记录的任务焦点和结果，提示下次应优先复核的 UI 风险。档案存放在用户指定的状态目录，不进入 Git，也不联网。Git 项目按 `origin` 远端地址的哈希定位档案，因此不同 worktree 会共享记录；没有远端时按本机项目路径定位。

## 与现有 Claude Code 配置的关系

本机的 `CLAUDE.md`、项目级规则和用户当前指令优先于这个 Skill。Claude Code 已安装 `ui-ux-pro-max`、`frontend-design` 或 `continuous-learning-v2` 时，不要把本档案当成替代品：

- `ui-ux-pro-max` 负责更广的设计系统、样式和技术栈检索，本仓库补充中文任务词、离线条目、颜色令牌验证和审查参考。
- `frontend-design` 负责视觉方向，本仓库补充任务流程、组件状态和验收证据。
- `continuous-learning-v2` 负责 Claude Code 的会话观察和项目级 instinct，本档案只记录 UI 验收信号，不读取会话内容，也不安装 Hook。

因此推荐在 Claude Code 中使用项目级 Skill，并显式调用 `/ui-design-toolkit`，不要覆盖已有的全局规则或同名 Skill。Codex 可以按 README 的用户级或项目级方式安装。

## 命令

从仓库根目录运行：

```powershell
python skills/ui-design-toolkit/scripts/adapt.py profile --project .
python skills/ui-design-toolkit/scripts/adapt.py record --project . --focus accessibility --outcome partial
python skills/ui-design-toolkit/scripts/adapt.py record --project . --focus responsive,interaction --outcome success
python skills/ui-design-toolkit/scripts/adapt.py clear --project .
```

可用 focus 为 `accessibility`、`responsive`、`interaction`、`visual`、`components`、`verification` 和 `performance`。`record` 不接受聊天内容或源码摘要，只保存 focus、结果和时间。`profile --json` 可供其他本地工具读取。

默认状态目录如下：

- Windows：`%LOCALAPPDATA%\agent-skills\ui-design-toolkit\projects\`
- macOS/Linux：`$XDG_STATE_HOME/agent-skills/ui-design-toolkit/projects/`，未设置时为 `~/.local/state/...`

Codex 可在 `config.toml` 的 `[shell_environment_policy.set]` 中将 `AGENT_SKILL_STATE_DIR` 指向集中状态根目录，例如 `D:\myTool\agent-skills\state`。脚本会在其下按 Skill 名和项目哈希分开保存。删除某项目档案只需运行 `clear`，不会删除项目文件。

## 如何理解近期建议和版本对比

每个关注点按写入顺序独立计算，其他任务的成功不会抵消该项风险。保留历史计数，取最近 6 次参与排序。`partial` 计 2 分，`blocked` 计 4 分，`success` 计 0 分。由近到远依次乘以 6/6 到 1/6。窗口内至少两次未完成会提示重复出现。连续 3 次成功清除该项旧提醒，再次出现问题时重新计分。没有未解决提醒且连续成功至少 2 次时显示为稳定。阈值是可复核的默认选择，仍需按当前任务验收。

`profile --json` 的 `priorities` 和 `stable` 各列前三项。`recent_partial`、`recent_blocked` 和 `success_streak` 反映近期表现，原有累计字段不变。`versions` 按安装内容指纹分组，每条任务只计一次，`by_focus` 可比较不同版本的同类任务。旧记录归入 `legacy`，不会改写。`version` 是记录格式版本，`skill_version` 是 Skill 内容指纹。比较时同时看样本数、任务难度和外部阻塞，不能单凭成功率认定改进有效。

不同终端和宿主应使用相同的 `AGENT_SKILL_STATE_DIR`。迁移前备份源和目标，核对同项目的记录与顺序，避免覆盖或重复导入。用 `profile --json` 核对路径、总数和 `ignored_lines`。出现无效行时保留原档，暂停追加并继续业务任务。不要把含本机路径的报告或原始档案提交到仓库。

## 如何把反馈用于改进

重复提醒用于定位问题。先用脱敏的最小案例复现，区分项目约束、外部环境和可复用的工具缺口。仅修改能解决该问题的指南或脚本，行为变化补回归用例。运行完整测试，复核最终差异和原有暂存内容。只有用户或宿主已有授权时才提交、推送，随后核对远端提交。脚本本身不会执行这些操作。

## 适用边界

这是显式反馈驱动的提醒器，不是自动评估器。它无法证明设计质量、效率提升或跨项目通用性。连续出现相同的 `partial` 或 `blocked` 信号后，再考虑把经过验证的做法沉淀到项目规则或 Claude Code 的学习系统中。
