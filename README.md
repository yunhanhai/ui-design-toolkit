# UI Design Toolkit

面向 Codex、Claude Code 和 Cursor 的 UI Skill。从设计 brief、截图或现有代码出发，完成视觉方向、交互原型、界面实现或体验审查。工作流适用于 Web、移动端和桌面应用，按任务加载所需指南。

An Agent Skill for designing, prototyping, building, and reviewing web, mobile, and desktop interfaces. It follows the Agent Skills format and works with project files and the preview tools already available to the agent.

[GitHub](https://github.com/yunhanhai/ui-design-toolkit) · [Gitee](https://gitee.com/yunhanhai/ui-design-toolkit) · [调研来源与数据](SOURCES.md)

## 安装

通过 GitHub 安装到当前项目。请在使用代理的项目目录中运行以下命令。

```bash
npx skills add yunhanhai/ui-design-toolkit --skill ui-design-toolkit
```

通过 Gitee 克隆后，从本地目录安装。下例假定当前目录是使用代理的项目目录，并把镜像克隆到同一父目录。

```bash
git clone https://gitee.com/yunhanhai/ui-design-toolkit.git ../ui-design-toolkit
npx skills add ../ui-design-toolkit --skill ui-design-toolkit
```

手动安装时，复制完整的 `skills/ui-design-toolkit` 目录到代理的 Skill 目录。Codex 的项目级目录是 `.agents/skills/`。从项目打开新的会话后，可以输入 `$ui-design-toolkit` 显式调用。[Agent Skills 规范](https://agentskills.io/specification)

## 能做什么

| 工作流 | 可用于 |
| --- | --- |
| 视觉设计与原型 | 根据 brief 或参考图确定视觉层级、内容和主操作，完成首屏或可交互原型 |
| 界面实现 | 沿用项目组件与主题，实现响应式布局、表单、数据表和加载、空态、错误态 |
| 移动端与桌面端 | 处理安全区、软键盘、触控区、系统返回、桌面窗口缩放与快捷键 |
| 设计系统 | 整理语义化设计令牌、组件变体、状态和主题，并对照现有组件验证 |
| 交互动效 | 定义转场、手势和重复操作的行为，验证减少动态效果设置 |
| 体验与无障碍审查 | 在实际入口复核主流程，按用户影响报告键盘、对比度、布局和反馈问题 |

## 试用

```text
使用 $ui-design-toolkit，为库存管理页做一个可交互原型。
重点验证手机宽度下的搜索、筛选和无结果恢复，沿用项目已有组件。
```

```text
使用 $ui-design-toolkit 审查现有结账表单。
检查键盘操作、错误提示、重试和窄屏布局，按影响列出可复现问题。
```

Skill 随包提供六份指南。安装后的指南可离线读取，预览和验证使用项目现有的浏览器、模拟器或检查命令。[查看 SKILL.md](skills/ui-design-toolkit/SKILL.md)

## 许可

本项目的原创内容采用 MIT 许可。调研目录链接到各个上游项目，项目本身的许可证见各自仓库。[MIT 许可证](LICENSE)
