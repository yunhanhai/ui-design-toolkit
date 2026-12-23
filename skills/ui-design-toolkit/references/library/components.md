# Components and interaction

Choose existing primitives first and inspect the installed library's API before adapting its behavior.

## modal-dialog | Modal dialogs · 弹窗、对话框与焦点
<!-- tags: modal dialog focus keyboard escape trap return 弹窗 对话框 焦点 键盘 关闭 -->
Give the dialog a useful accessible name and choose initial focus from its task. Keep keyboard focus in an open modal, make the background inert, and provide the expected close behavior. Restore focus to the trigger or a logical successor if the trigger disappears.

Test open, Tab, Shift+Tab, Escape where appropriate, close, and reopen. Check a long dialog at narrow width and an error near the bottom. Verify that transitions and nested overlays preserve the focus lifecycle. [WAI-ARIA dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)

## form-validation | Form errors and submission · 表单错误与提交
<!-- tags: form validation error summary submit label invalid 表单 校验 错误 提交 标签 -->
Keep a persistent label and associate instructions and errors with the field. Show validation at a moment when the user can act on it. Preserve valid entries and the attempted value after failure. A long form can use an error summary linking to fields. Let the application distinguish invalid input from server or network failure.

Test empty, malformed, corrected, and valid input. Use the form's submit event so pointer and keyboard paths share behavior. Confirm that success corresponds to the actual operation and that retries do not accidentally duplicate it.

## ime-composition | IME and keyboard shortcuts · 中文输入法、回车与组合输入
<!-- tags: ime composition composing enter keyboard shortcut chat search input 输入法 中文 日文 韩文 拼音 回车 组合输入 -->
Treat composition as an active text-editing phase. An Enter key used to accept an IME candidate should leave the candidate in the field. Gate custom submit shortcuts on the composition state, use the project's tested handling for composition events, and preserve the visible submit action.

For live search, avoid requesting or replacing results from an unfinished composition when that would disrupt entry. Check both Enter and Shift+Enter semantics. Test with a real IME in the target browser because synthetic composition events cover only part of the behavior.

## search-combobox | Search and comboboxes · 搜索建议与组合框
<!-- tags: combobox autocomplete suggestion search listbox 搜索 联想 自动补全 组合框 建议 -->
Distinguish free text from a selected option and make the current result count or no-results state useful. Preserve the typed query while suggestions load. Keep the active option, keyboard focus, and accessible expanded state aligned with the component library's pattern.

Check Arrow keys, Enter, Escape, Tab, and a delayed response after the query changes. For an async combobox, accept results only from the current request. Verify that choosing an option performs the documented action. [WAI-ARIA combobox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)

## data-table | Data tables and selection · 表格、排序与批量操作
<!-- tags: table grid row column selection sort filter batch 表格 排序 列 行 选择 批量 -->
Show units, sorting, and filter scope. Keep comparable values aligned and let users inspect truncated values. State whether selection covers the current page or all filtered records. Expose the effect of a batch action on its actual selection.

Use a semantic table for tabular reading. Choose an interactive grid only when its keyboard interaction model is needed and implemented. Test keyboard access, narrow scrolling, empty results, long values, and partial batch failure. [WAI-ARIA table pattern](https://www.w3.org/WAI/ARIA/apg/patterns/table/)

## async-results | Loading and request order · 加载、筛选与异步竞态
<!-- tags: async race loading request filter stale refresh debounce 异步 竞态 加载 筛选 旧数据 请求 刷新 -->
Define which content remains usable while a request is pending. If old results stay visible, indicate that they belong to the prior state. Apply a response only if it belongs to the latest relevant request, including an A → B → A sequence. Use request identity or the framework's query lifecycle when value comparison alone is insufficient.

Verify a slow first request, a faster later request, an error after a successful newer response, and retry. Cancel obsolete work where supported and retain useful cached data according to the application's data contract.

## empty-recovery | Empty states and recovery · 空态、无结果与恢复
<!-- tags: empty no-results first-use reset filter permission offline 空态 无结果 首次使用 清除筛选 离线 -->
Identify why the screen is empty. No records, no matches, permission limits, and a failed request require different information and next actions. Keep context such as the query, current filters, and date range visible.

Provide a recovery action the application can actually perform. Check clearing filters, creating the first record, requesting access, or retrying as appropriate. Keep decorative content proportionate to the explanation and next action.

## destructive-action | Consequential actions · 删除、撤销与确认
<!-- tags: destructive delete confirm undo irreversible cancel 删除 撤销 确认 危险操作 -->
Show the object and effect of the action. Use a confirmation when the consequence warrants it and provide undo when the application supports safe reversal. Match the wording to what is lost, canceled, or changed.

Check the focused control after removal, cancel behavior, batch scope, and request failure. Avoid displaying completion before the server or local state has committed the operation.

## navigation-state | Navigation and history · 导航、返回与深链接
<!-- tags: navigation back history route tabs breadcrumbs deep-link 导航 返回 历史 路由 标签页 深链接 -->
Keep the current location and available destinations understandable. Choose links for navigation and buttons for actions. Preserve search, filters, and pagination in the URL when they are part of the shareable or restorable state.

Verify direct entry, Back and Forward, reload, and return from detail to list. For tabs, implement the library's keyboard and selection model and maintain the association between each tab and panel. [WAI-ARIA tabs pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)

## toast-status | Status and notifications · 消息提示与状态播报
<!-- tags: toast status notification alert live-region screen-reader 提示 通知 状态 播报 读屏 -->
Place feedback where users expect the result. Associate field errors locally and reserve global notifications for events that cross the current task. Use an appropriate live region for a status that needs announcement while preserving the user's focus.

Check repeated notifications, queued failures, a dismissed message, and long text. Consequential information needs enough persistence or another place where the user can retrieve it. Verify announcements with assistive technology when available.

## media-control | Motion and media controls · 动效、媒体与减少动态效果
<!-- tags: animation transition motion reduced-motion video carousel pause 动效 动画 减少动态效果 视频 轮播 暂停 -->
Identify what movement communicates and keep frequent actions interruptible. Provide reduced motion with the same result and useful feedback. For auto-updating or moving content, apply the relevant pause, stop, or hide requirements.

Check rapid repeat input, transitions while focus moves, and reduced motion. For media, verify labels, keyboard controls, captions where required, and a useful loading or error state. [WCAG pause, stop, hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

## image-gallery | Image gallery and cover preview · 图库、封面预览、图片加载失败
<!-- tags: thumbnail lightbox reorder swipe swiper album loading 图片预览 查看大图 图集 相册 缩略图 多图 轮播图 封面 设为封面 图片占位 图片加载 -->
Track the cover and the selected image by stable ID. Reorder the gallery, save and reopen it. Check that the cover and image order match the saved choices. If the cover is removed, show which image replaces it or prompt for a choice. At the upload limit, explain how to make room and keep existing items intact.

Test an empty gallery, a single image, several images and an unavailable cover. Distinguish loading, failed and empty states. Open a later thumbnail, then repeat with an earlier image missing. If the viewer skips unavailable images, look up the selected ID in the filtered list and use its position as the starting index. Give controls accessible names, offer buttons alongside swipe or drag, and return focus to the invoking thumbnail or its nearest surviving neighbor on close.

## virtualized-list | Long lists and performance · 长列表与虚拟滚动
<!-- tags: virtualization virtualized list performance render scroll focus 长列表 虚拟滚动 性能 渲染 -->
Measure the visible slowdown before choosing virtualization. Account for variable row height, keyboard movement, focus on recycled items, and accessibility exposure. Prefer the component library's supported pattern when available.

Verify filtering, selection, scrolling to an item, and restoration after detail navigation. Keep a stable identifier for each item. Check that a focused or selected item does not silently become another record after rendering changes.
