# 项目自适应档案

`scripts/adapt.py` 为重复使用 UI Design Toolkit 的项目保留一份本机档案。它根据明确记录的任务焦点和结果，提示下次应优先复核的 UI 风险。档案存放在用户指定的状态目录，不进入 Git，也不联网。Git 项目按 `origin` 远端地址的哈希定位档案，因此不同 worktree 会共享记录；没有远端时按本机项目路径定位。

## 与现有 Claude Code 配置的关系

本机的 `CLAUDE.md`、项目级规则和用户当前指令优先于这个 Skill。Claude Code 已安装 `ui-ux-pro-max`、`frontend-design` 或 `continuous-learning-v2` 时，不要把本档案当成替代品：

- `ui-ux-pro-max` 负责更广的设计系统、样式和技术栈检索，本仓库补充中文任务词、离线条目、颜色令牌验证和审查参考。
- `frontend-design` 负责视觉方向，本仓库补充任务流程、组件状态和验收证据。
- `continuous-learning-v2` 负责 Claude Code 的会话观察和项目级 instinct，本档案只记录 UI 验收信号，不读取会话内容，也不安装 Hook。

因此推荐在 Claude Code 中使用项目级 Skill，并显式调用 `$ui-design-toolkit`，不要覆盖已有的全局规则或同名 Skill。Codex 可以按 README 的用户级或项目级方式安装。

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

## 适用边界

这是显式反馈驱动的提醒器，不是自动评估器。它无法证明设计质量、效率提升或跨项目通用性。连续出现相同的 `partial` 或 `blocked` 信号后，再考虑把经过验证的做法沉淀到项目规则或 Claude Code 的学习系统中。
