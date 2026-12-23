# UI Design Toolkit

面向 Codex、WorkBuddy、Claude Code 和 Cursor 的 UI Skill。从设计 brief、截图或现有代码出发，完成视觉方向、交互原型、界面实现或体验审查。内置 49 个中英关键词可检索条目和三套可导出的起始配色，按任务加载指南。

An Agent Skill for designing, prototyping, building, and reviewing web, mobile, and desktop interfaces. It follows the Agent Skills format and works with project files and the preview tools already available to the agent.

[GitHub](https://github.com/yunhanhai/ui-design-toolkit) · [Gitee](https://gitee.com/yunhanhai/ui-design-toolkit) · [调研来源与数据](SOURCES.md) · [与 UI/UX Pro Max 的比较](docs/comparison-ui-ux-pro-max.md)

## 安装

### 在本机的 Codex 对话中使用

安装到当前用户后，同一台机器上的本地 Codex 项目都可以发现这个 Skill。

```bash
npx skills add yunhanhai/ui-design-toolkit --skill ui-design-toolkit --agent codex --global --copy
```

手动安装时，将完整的 `skills/ui-design-toolkit` 目录放到 `~/.agents/skills/`。Windows PowerShell 中，此目录为 `$env:USERPROFILE\.agents\skills`。如果已在 Windows 克隆本仓库，可从仓库根目录运行以下命令建立目录联接，让 Codex 直接读取本地源码。用户级目录中已经安装同名 Skill 时，沿用现有安装方式更新即可。

```powershell
$skillSource = (Resolve-Path -LiteralPath '.\skills\ui-design-toolkit').Path
$skillRoot = Join-Path $env:USERPROFILE '.agents\skills'
New-Item -ItemType Directory -Path $skillRoot -Force | Out-Null
New-Item -ItemType Junction -Path (Join-Path $skillRoot 'ui-design-toolkit') -Target $skillSource
```

目录联接随本地源码更新。使用复制安装时，可以重新运行安装命令获取新版本。[Codex Skill 文档](https://developers.openai.com/codex/skills)

### 在 Claude Code 中使用

Claude Code 使用同一套 `SKILL.md` 结构，但本机的 `CLAUDE.md`、项目规则和已有 Skill 优先。你的环境若已有 `ui-ux-pro-max` 或 `frontend-design`，不要把本仓库覆盖安装到全局。建议只在需要中文检索、离线配色验证或本仓库审查参考的项目中安装并显式调用。

在目标项目根目录运行：

```bash
npx skills add yunhanhai/ui-design-toolkit --skill ui-design-toolkit --agent claude-code
```

Windows 用户已克隆本仓库时，也可以从目标项目根目录建立项目级目录联接。示例假设两个仓库在同一父目录下，其他位置请调整第一行的路径。

```powershell
$skillSource = (Resolve-Path -LiteralPath '..\ui-design-toolkit\skills\ui-design-toolkit').Path
$skillRoot = Join-Path (Get-Location) '.claude\skills'
New-Item -ItemType Directory -Path $skillRoot -Force | Out-Null
New-Item -ItemType Junction -Path (Join-Path $skillRoot 'ui-design-toolkit') -Target $skillSource
```

从目标项目打开 Claude Code，在新会话中输入 `/ui-design-toolkit 审查图库缩略图与大图是否一致`。项目级安装沿用现有的 `~/.claude/CLAUDE.md`、`~/.claude/rules` 和学习 Hook。

### 在 WorkBuddy 中使用

WorkBuddy 桌面端的用户级技能目录为 `~/.workbuddy/skills/`。复制完整的 `skills/ui-design-toolkit` 目录到这里，或在 Windows 仓库根目录建立目录联接。目录联接会跟随本地源码更新。

```powershell
$skillSource = (Resolve-Path -LiteralPath '.\skills\ui-design-toolkit').Path
$skillRoot = Join-Path $env:USERPROFILE '.workbuddy\skills'
New-Item -ItemType Directory -Path $skillRoot -Force | Out-Null
New-Item -ItemType Junction -Path (Join-Path $skillRoot 'ui-design-toolkit') -Target $skillSource
```

在「专家·技能·连接器 → 技能 → 已安装」中确认 `ui-design-toolkit` 已启用，新对话中输入「请使用 ui-design-toolkit 技能……」。已有同名入口时，按原安装方式更新。[WorkBuddy 技能文档](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

### 只为当前项目安装

在使用代理的项目目录运行以下命令。Codex 的项目级目录是 `.agents/skills/`。

```bash
npx skills add yunhanhai/ui-design-toolkit --skill ui-design-toolkit --agent codex
```

也可以从 Gitee 克隆到同一父目录，再从本地安装。

```bash
git clone https://gitee.com/yunhanhai/ui-design-toolkit.git ../ui-design-toolkit
npx skills add ../ui-design-toolkit --skill ui-design-toolkit --agent codex
```

## 能做什么

| 工作流 | 可用于 |
| --- | --- |
| 设计检索 | 用中英关键词查找任务结构、视觉决策、组件行为、图表和技术栈集成指南 |
| 视觉设计与原型 | 根据预约、业务处理、阅读等任务确定页面结构，再选择层级、密度、字体和配色 |
| 界面实现 | 沿用项目组件与主题，处理表单、数据表、焦点、输入法和异步请求状态 |
| 移动端与桌面端 | 处理安全区、软键盘、触控区、系统返回、桌面窗口缩放与快捷键 |
| 设计系统 | 导出起始配色，整理令牌、组件变体、主题和跨页面设计决策，并验证实际消费者 |
| 交互动效 | 定义转场、手势和重复操作的行为，验证减少动态效果设置 |
| 体验与无障碍审查 | 在实际入口复核主流程，按用户影响报告键盘、对比度、布局和反馈问题 |

## 在新对话中使用

在 Codex 中打开要设计或审查的本地项目，新建对话，输入 `$ui-design-toolkit` 和任务。若刚安装的 Skill 没出现，重启 Codex 后再试。[Codex Skill 文档](https://developers.openai.com/codex/skills)

```text
使用 $ui-design-toolkit，为库存管理页做一个可交互原型。
重点验证手机宽度下的搜索、筛选和无结果恢复，沿用项目已有组件。
```

```text
使用 $ui-design-toolkit 审查现有结账表单。
检查键盘操作、错误提示、重试和窄屏布局，只交付可复现的问题和修复建议。
```

安装后的指南和知识条目可离线读取，预览和验证使用项目现有的浏览器、模拟器或检查命令。没有 Python 时，可以直接阅读相应 Markdown 指南。[查看 SKILL.md](skills/ui-design-toolkit/SKILL.md)

## 离线检索与配色

在本仓库根目录运行以下命令。安装后从其他目录使用时，将脚本路径替换为已安装 Skill 内的绝对路径。脚本需要 Python 3.9 或更新版本，使用标准库。

```bash
python skills/ui-design-toolkit/scripts/search.py "医疗预约 手机" --domain workflow
python skills/ui-design-toolkit/scripts/search.py "中文输入法 回车" --domain component
python skills/ui-design-toolkit/scripts/search.py "图库 封面 图片预览" --domain component
python skills/ui-design-toolkit/scripts/search.py "react-native" --domain stack --json
python skills/ui-design-toolkit/scripts/palette.py neutral
python skills/ui-design-toolkit/scripts/palette.py dark --format json
```

长期在同一个项目中使用时，可以用本机自适应档案汇总明确的验收结果：

```bash
python skills/ui-design-toolkit/scripts/adapt.py profile --project .
python skills/ui-design-toolkit/scripts/adapt.py record --project . --focus accessibility --outcome partial
```

本机档案记录任务焦点、结果、时间和 Skill 版本指纹，不采集聊天内容，不改项目文件，不联网。各焦点按近期结果排序，连续 3 次成功后解除旧提醒。用 `profile --json` 查看各版本同类任务的计数。[自适应档案说明](docs/adaptive-profile.md)

检索返回原始文件、匹配词和建议正文。没有合适条目时返回空结果。配色可输出 CSS 或 JSON，每次导出都会验证九组纯色 sRGB 对比度。实际透明度、组件状态、图片背景和焦点效果需要在界面中继续验证。检索和配色工具只读取随包文件并输出到终端。[检索指南](skills/ui-design-toolkit/references/retrieval.md)

## 项目验证

```bash
python -m unittest discover -s tests -v
```

测试覆盖中英检索、无匹配查询、词边界、颜色对比度、跨目录执行、错误参数处理、档案恢复与版本统计。[测试用例](tests/test_toolkit.py)

## 许可

本项目的原创内容采用 MIT 许可。调研目录链接到各个上游项目，项目本身的许可证见各自仓库。[MIT 许可证](LICENSE)
