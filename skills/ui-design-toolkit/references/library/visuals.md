# Visual decisions

Make these choices against real content and the existing brand. The examples provide starting points for a concrete screen.

## typography-hierarchy | Type hierarchy · 字体、字号与层级
<!-- tags: typography font heading body hierarchy cjk chinese 字体 排版 字号 行高 中文 字重 -->
Choose roles for page title, section title, body, label, caption, and data. Distinguish roles through size, weight, spacing, and placement. For ordinary web reading, 16 CSS px body text is a useful starting point to inspect with the actual typeface and audience. Dense tools may need a different scale while retaining readable labels and text resizing.

For a new direction, consider Bricolage Grotesque with Source Sans 3 for a product page, Instrument Serif with DM Sans for editorial content, or IBM Plex Sans with IBM Plex Mono for technical information if available and licensed. Use the project font pipeline and a tested Chinese fallback such as a system CJK sans. Check mixed scripts, bold weights, numbers, punctuation, and late font loading.

## semantic-color | Color roles and themes · 语义配色与暗色主题
<!-- tags: color palette contrast theme dark light semantic token 配色 色彩 对比度 暗色 深色 主题 色板 -->
Start with canvas, surface, text, secondary text, action, action text, critical action, border, and focus roles. Check foreground and background together in every state that the screen exposes. Use color to reinforce labels and hierarchy. For a new project, inspect the bundled starter palettes through the palette tool, then map the chosen roles to project tokens.

Dark mode needs its own surface hierarchy and readable status colors. Inspect image edges, disabled states, focus indicators, overlays, and charts in both themes. A computed contrast ratio applies to that color pair with its actual opacity and background.

## layout-density | Density and spacing · 密度、留白与间距
<!-- tags: density spacing layout grid rhythm whitespace compact 密度 间距 留白 网格 紧凑 -->
Choose density from the volume of information, frequency of use, and input method. Group controls and values that support the same decision. A spacing scale such as 4, 8, 12, 16, 24, 32, and 48 px can establish a rhythm in new work, then adapt it to content and platform units.

A dense table can use compact rows and clear alignment while keeping controls reachable. A public page can allocate more space to explanation and images. Check that increased density preserves target spacing, visible focus, and error messages.

## visual-character | Composition and character · 视觉方向与风格
<!-- tags: style composition minimal editorial expressive brand art-direction 风格 构图 视觉 品牌 极简 编辑 -->
Describe a direction with concrete decisions. An editorial layout might use a large serif title, a measured text column, and a full-width image. A working console might use strong alignment, restrained surfaces, and one emphasis color for the next action. A playful learning screen might use expressive illustration with stable navigation and readable content.

Select one or two treatments that relate to the product. Check whether removing an effect improves comprehension. Judge the result with real content and interaction states, including a quiet screen with little data.

## imagery-crop | Images and visual assets · 图片、裁切与素材
<!-- tags: image photography illustration asset crop hero logo 图片 摄影 插画 素材 裁切 视觉资产 -->
Choose the asset by what it explains or helps users recognize. Preserve the important subject through responsive crops and supply useful alternative text for informative images. Reserve image dimensions to prevent layout shifts. Load the image needed immediately according to the project's performance conventions.

Use supplied assets or assets with an appropriate license. Verify font and image rights when redistributing files. Test missing and slowly loaded images, narrow crops, and text placed over the actual image.

## responsive-composition | Responsive layout · 响应式、断点与重排
<!-- tags: responsive breakpoint reflow mobile overflow narrow layout 响应式 断点 重排 窄屏 手机 溢出 -->
Choose breakpoints where content stops working. Define the order of information and the location of primary actions when columns collapse. Prefer a flexible layout with appropriate minimum sizes, wrap behavior, and a bounded text width.

Test just before and after content-driven breakpoints as well as common device sizes. Include long names, mixed scripts, zoom, and an open keyboard on mobile. Keep necessary two-dimensional content such as a data table in an explicitly scrollable region with its row and column relationships intact.

## direction-localization | Localization and direction · 多语言、RTL 与文本方向
<!-- tags: rtl arabic hebrew localization internationalization logical bidi translation 阿拉伯语 右到左 多语言 国际化 翻译 -->
Use logical spacing and alignment where appropriate and set the document or component direction explicitly. Mirror directional navigation when required by the platform. Preserve the meaningful direction of numbers, media controls, code, and data axes according to the content.

Test mixed right-to-left and left-to-right strings, longer translations, dates, currency, and phone numbers. Prefer content-driven widths and explicit wrapping behavior. Verify the actual route in each supported direction.

## icon-language | Icons and visual labels · 图标与文字标签
<!-- tags: icon symbols lucide phosphor label decorative stroke 图标 符号 标签 线宽 -->
Use the project's icon family and a consistent optical size. Give interactive icons an accessible name that describes the action. Add a visible label when an icon is unfamiliar or ambiguous. Decorative icons should have appropriate semantics so they do not repeat nearby text.

Check hit regions, focus, disabled treatment, and high-contrast display. For status, combine the symbol or color with wording that makes the state clear.
