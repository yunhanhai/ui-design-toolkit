# 与 UI/UX Pro Max 的对照

比较日期为 2026 年 12 月 9 日。UI/UX Pro Max 对照版本为 `9ea32ac`，UI Design Toolkit 的改进前版本为 `7f9cc90`。比较依据包括实际 Skill 入口、检索代码、数据文件和四组本地查询。以下结果描述这些版本和查询的行为。[UI/UX Pro Max 对照提交](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/9ea32acb021f2a8cc1389cc941f9219c75d16e8e) · [Toolkit 改进前版本](https://github.com/yunhanhai/ui-design-toolkit/tree/7f9cc902f40e5d6ae63acc5b6f3c3a335be5fa32)

## 能力比较

| 维度 | UI/UX Pro Max 对照版本 | Toolkit 改进前 | 本次实现 |
| --- | --- | --- | --- |
| 设计知识 | 入口声明 80 种可搜索风格、194 个产品与配色方案、74 组字体、141 条 UX 指南、23 个技术栈 | 六份流程指南 | 47 个可搜索条目，覆盖 10 类工作流、8 类视觉决策、12 类组件行为、6 类数据展示和 11 类技术栈集成 |
| 检索方式 | 本地 CSV、BM25、领域和技术栈查询，包含多语言关键词归一化 | 直接阅读 Markdown | Markdown 单一来源，中英关键词检索，返回条目、匹配词和原始文件 |
| 系统化设计 | 产品、风格、配色、字体与布局组合，支持设计系统持久化、预览与令牌导出 | 设计令牌原则 | 按用户任务选择屏幕结构，补充设计决策记录、主题与页面差异的维护方式 |
| 配色交付 | 广泛的产品配色与 CSS、DTCG 令牌导出 | 提醒检查对比度 | 三套原创起始配色，CSS 或 JSON 输出，逐一检查九组纯色 sRGB 对比度 |
| 组件细节 | 专项 UX 数据、技术栈条目与示例 | 加载、空态、错误与成功状态 | 增加输入法组合输入、组合框、焦点恢复、表格选择、请求竞态与虚拟列表指南 |
| 安装与依赖 | Python 检索和配套 CLI，适配多个代理 | Codex 安装说明，两个本地入口 | 保留标准 Skill 结构，脚本使用 Python 标准库，补充 WorkBuddy 本地安装说明 |

上游的知识覆盖、风格数量和生成工具仍然更广。Toolkit 的当前实现集中在常见 UI 任务的决策、可执行的小工具和验收方法。需要更广泛的行业配色或特定框架 API 时，应继续查阅相应资料和安装版本的官方文档。[上游 Skill 入口](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9ea32acb021f2a8cc1389cc941f9219c75d16e8e/.claude/skills/ui-ux-pro-max/SKILL.md)

## 本地查询观察

| 查询与模式 | 上游观察 | 本次采用的处理 |
| --- | --- | --- |
| `医疗预约 手机 表单 --domain product` | 当前上游能命中 Healthcare App 和 Medical Clinic | 按预约任务检索，首项为 booking-flow，包含时间段、无可预约时段、改期与提交结果 |
| `中文输入法 回车 提交 --domain ux` | 此次查询返回 0 条 | 在组件指南中加入 IME composition 条目和中文标签，说明候选词确认与提交的关系 |
| `hospital appointment accessible mobile --design-system` | 返回 General 类别与 Hero + Features + CTA，并标记 reasoning_default 为 true | 把预约工作流作为布局选择的起点，分别定义确认、请求受理和无可用时间的行为 |
| `admin dashboard inventory dense --design-system` | 生成了工作台结构，产品身份命中 Smart Home/IoT Dashboard | 直接按库存处理任务定位 operations-workspace，明确记录、筛选、批量操作与返回状态 |

这些例子说明检索结果需要结合屏幕任务判断。它们未覆盖上游的全部查询表达，也未进行多模型盲测。Toolkit 的排序分值只用于当前查询的词项匹配排序。对无匹配输入，工具返回空结果并保留显式的 `matched: false` 状态。[上游检索实现](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9ea32acb021f2a8cc1389cc941f9219c75d16e8e/src/ui-ux-pro-max/scripts/core.py)

## 验证方法

在仓库根目录运行以下命令。

```bash
python -m unittest discover -s tests -v
```

测试覆盖中英查询的首项相关性、无匹配与模糊输入、域过滤、Unicode 归一化、词边界、结果数量、已知对比度值、非法颜色、低对比度拒绝、异目录执行及 CLI 错误参数。安装检查另行验证脚本、知识文件和许可证随 Skill 一起安装。

本次运行通过 14 项自动检查，其中检索相关性包含 33 组中英文查询。复制安装后的 18 个 Skill 文件与源码一致。另使用独立模型会话完成一份中文 Vue 库存后台的设计交付，提供了输入法、批量选择、请求顺序、详情返回及指标口径的验收条件。该试用把相关资源作为文本提供，验证范围限于设计交付内容。

配色工具校验的是声明的纯色 sRGB 组合。实际界面的透明度、叠层、图像背景、组件状态和焦点相邻色仍需运行时检查。原生设备及辅助技术行为按任务和可用环境验证。[WCAG 对比度说明](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

## 来源与实现

新增条目和脚本由本项目编写。上游比较帮助确定了知识检索、设计决策持续维护和令牌交付的改进方向。可访问性与平台行为条目链接到相应公开标准或官方文档。两项项目都采用 MIT 许可，分别维护各自的内容与版本。[Toolkit 来源记录](../SOURCES.md) · [UI/UX Pro Max 许可](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9ea32acb021f2a8cc1389cc941f9219c75d16e8e/LICENSE)
