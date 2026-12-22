# Data displays

Choose the display from the comparison the user needs to make. Inspect the available values, units, aggregation, missing data, and time range before selecting a chart.

## chart-trend | Change over time · 趋势与时间序列
<!-- tags: trend time-series line area history growth 趋势 时间序列 折线 面积 增长 -->
Use a line when continuity and change over time matter. Show gaps for missing observations when interpolation would mislead. Keep interval spacing proportional to time and identify the time zone. Use area only when its filled magnitude supports the comparison.

Check sparse and dense periods, zero and negative values, and a changed time range. Provide exact values through a readable table, summary, or accessible inspection method.

## chart-comparison | Compare and rank · 比较、排名与柱状图
<!-- tags: comparison ranking bar column category compare 比较 排名 柱状 条形 类别 -->
Use aligned bars or a dot plot for category comparisons. Sort by a meaningful order and show units. Bars encode magnitude through length, so use a zero baseline unless a clearly explained alternative encoding supports the question.

Check long category labels, many categories, ties, and negative values. A table can serve a task that requires exact repeated comparisons or actions on each record.

## chart-distribution | Distribution and outliers · 分布与异常值
<!-- tags: distribution histogram boxplot percentile outlier latency 分布 直方图 分位数 异常值 延迟 -->
Use a histogram to show frequency across explicit bins, or a box plot when readers understand its statistics. Explain the sample count and what each range represents. Identify outliers with the context needed to investigate them.

Check how bin width changes the impression and whether a small sample makes the shape unreliable. Include median or percentiles when they answer the task more directly than an average.

## chart-relationship | Relationships · 散点、相关性与气泡图
<!-- tags: scatter correlation relationship bubble x-y 散点 相关 关系 气泡 -->
Use a scatter plot for paired values and state the units on both axes. Add a third encoding such as size only when users need it and can read its legend. For dense data, inspect overlap and the effect of aggregation.

Keep correlation claims tied to the available evidence. Check extreme values, missing pairs, axis transformations, and a text or table route to the information.

## chart-composition | Parts of a whole · 占比与构成
<!-- tags: composition share proportion part-to-whole pie donut stacked 占比 构成 饼图 环图 堆叠 -->
Use a small set of clearly labeled parts with a known total. Stacked bars can compare composition across groups, while a single part-to-whole chart can suit a simple overview. Use a comparison display when small differences are the user's task.

Check that parts and total share the same scope and time period. Explain exclusions and rounding. Handle zero totals and missing categories explicitly.

## metric-context | Metrics and status · 指标口径、零值与缺失
<!-- tags: metric kpi measure denominator missing zero stale delta 指标 口径 分母 零值 缺失 过期 增幅 -->
Show the unit, scope, period, and denominator needed to interpret a value. Define the comparison behind a delta. Keep zero, unknown, missing, and stale data distinct. Show loading as a temporary state instead of a meaningful number.

Test a changed filter, a partial dataset, delayed refresh, and a percentage with a zero denominator. Use a concise definition near the metric when its meaning is unfamiliar.

## chart-resize | Resizing charts in fullscreen views · 全屏与图表尺寸
<!-- tags: canvas resize resizing resizeobserver echarts fullscreen fullscreenchange full-screen reflow 大屏 看板缩放 退出全屏 全屏 图表缩放 图表尺寸 图表容器 画布溢出 容器变化 图表自适应 -->
A chart can keep its old dimensions when its panel changes size without a window resize. Observe the chart host with `ResizeObserver`. After the layout settles and the panel has nonzero dimensions, call the chart library's resize method. Coalesce repeated notifications, avoid changing the observed panel's size in the callback, and disconnect the observer on teardown.

Test a narrow panel, a wide panel, fullscreen entry and exit, then the original width again. Include a panel change at a fixed viewport. Compare the rendered plot surface with the intended content box in CSS pixels, allowing for padding and subpixel rounding. A high-density canvas can have a larger backing buffer. Check long values, labels, legends and controls for clipping after each transition.
