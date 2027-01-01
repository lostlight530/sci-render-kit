# December 2026 retrospective — Stage L | 十二月迄今科研重建

- Repository: lostlight530/sci-render-kit; Stage L / 2026-Q4, record status `SOURCE_BOUNDED / MONTH_TO_DATE / QUARTER_OPEN`
- Logical event window: December 1 00:00 Asia/Shanghai through actual selected-source cutoff 2026-12-27T03:01:25.529Z UTC (2026-12-27T11:01:25.529+08:00); current day and month are incomplete
- Successor acquisition scope: after original 2026-12-10T05:49:20Z UTC source cutoff, through 2026-12-27T03:01:25.529Z; connector release-list reread interval 2026-12-27T03:01:23.994Z–2026-12-27T03:01:25.529Z UTC. This is retrospective known-source retrieval, not an originally scheduled or prospective full-month capture.
- Current repository boundary: fixed main `f0367bcc3aa512839339a81b5afe349aa281c153`, unchanged earlier source/contract owners; external version tags individually resolved, direct release detail and selected source diffs read. No new Native engineering run or Independent A-series credit claimed.
- Prior Dec10 selected release objects: 2; successor selected release objects: 2; cumulative selected December release objects: 4 within this bounded scope, not a universal census. Existing prior object identities and windows remain fixed.
- Roles: same contributing assistant source analysis, explicit evidence and documentary self-review, with maintainer-controlled delivery. Independent scientific replication or peer review not performed.

## Source-selection and current scope | 选源与覆盖

Known-source U.S./international upstream GitHub release list route: `releases?per_page=30&page=1`, one returned page per repository. Retain stable released objects in the successor interval that address the current research question; exact tags, immutable commit identity, related implementation/test-source references and publication time are registered separately. Each returned page extends before the prior cutoff; no assertion about private releases, unlisted tags, deleted records, unpublished changes or global search completeness. Related earlier merges, implementation detail, checked-in fixtures and supplier documentation are source context, never new event objects or independent experiment samples.

| Known repository | Returned | Newest publication UTC | Oldest returned publication UTC | Selected successor objects |
| --- | ---: | --- | --- | ---: |
| [vega/altair releases](https://github.com/vega/altair/releases) | 30 | 2026-12-07T13:55:40Z | 2024-03-23T15:24:36Z | 0 |
| [antvis/G2 releases](https://github.com/antvis/G2/releases) | 30 | 2026-12-01T13:29:46Z | 2024-06-24T09:35:13Z | 0 |
| [plotly/plotly.js releases](https://github.com/plotly/plotly.js/releases) | 30 | 2026-12-22T18:25:33Z | 2024-09-10T20:58:34Z | 1 |
| [plotly/plotly.py releases](https://github.com/plotly/plotly.py/releases) | 30 | 2026-12-23T20:31:01Z | 2024-04-17T15:27:19Z | 1 |
| [vega/vega-lite releases](https://github.com/vega/vega-lite/releases) | 30 | 2026-10-08T14:27:59Z | 2023-06-26T17:55:13Z | 0 |
| [matplotlib/matplotlib releases](https://github.com/matplotlib/matplotlib/releases) | 30 | 2026-09-11T03:48:24Z | 2023-07-05T20:58:47Z | 0 |

Change 7570 was merged before the original Dec10 source cutoff, while publication of v4.4.0 is in the successor interval. The Python wrapper change links to a fixed package dependency, not a second independent renderer trial. The wrapper PR has 179 changed files; first 100 were read, not full generated file coverage.

| Object ID | Exact published release and tag commit | Publication UTC / Asia-Shanghai | Evidence lens |
| --- | --- | --- | --- |
| O-D27-01 | [plotly/plotly.js v4.4.0](https://github.com/plotly/plotly.js/releases/tag/v4.4.0) · Release 493326379 · [169195fcbad3f3fe6ba0e7907a5c48ad23cb600c](https://github.com/plotly/plotly.js/commit/169195fcbad3f3fe6ba0e7907a5c48ad23cb600c) | 2026-12-22T18:25:33Z / 2026-12-23T02:25:33.000+08:00 | S-D27-01; Date-axis duration, link label semantics and automatic positioning |
| O-D27-02 | [plotly/plotly.py v7.3.0](https://github.com/plotly/plotly.py/releases/tag/v7.3.0) · Release 495192397 · [386d31158f8da930ae60d49a07f59ec51f75a840](https://github.com/plotly/plotly.py/commit/386d31158f8da930ae60d49a07f59ec51f75a840) | 2026-12-23T20:31:01Z / 2026-12-24T04:31:01.000+08:00 | S-D27-02; Versioned wrapper-to-renderer dependency |

Read [prior method](STAGE_BRIEF.md) · [source/object register](SOURCE_OBJECT_REGISTER.md) · [comparison chart](EVIDENCE_CHART.md) · [review](RESEARCH_REVIEW.md). The detailed source relationships in each section retain the same originating source families.

## December follow-up | A figure's declared intent, renderer semantics and the recipient view

October's [responsive-layout part](L1_PLOTLYJS_V412.md) and [image-mark alignment part](L2_VEGALITE_V650.md) separated unchanged source data from a possibly changed rendered representation. November's [retrospective](MONTH_2026_11_RECONSTRUCTION.md) distinguished loadability, meaningful reading and an equivalent alternative representation. December 10 extended that question to selected Altair and G2 changes in the current [Stage brief](STAGE_BRIEF.md). The following continuation uses two new version objects from one Plotly family. The first is the rendering library release and the second the Python wrapper that declares an update to that rendering target. The relation matters more than adding a separate count for every generated schema file.

### 1. Renderer release: specify a meaningful duration, not an arbitrary axis distance

Plotly.js v4.4.0 includes date-axis error bars in its release record. [Change 7570](https://github.com/plotly/plotly.js/pull/7570/files) was merged before the December 10 original cutoff, but the selected stable release was published December 22 UTC, December 23 Shanghai. We preserve the earlier implementation date and later publication date as different events. The merge is an ancestor of the resolved v4.4.0 tag.

The source of the patch distinguishes the date axis from linear and logarithmic axes. It permits date-axis error bars under suitable options but returns before calculating percent or square-root types on a date scale: applying those transforms to measurements from an epoch would not give a meaningful interval. The published notes describe lengths in milliseconds. The patch includes a date-axis image fixture and tests for error-bar calculation and hover rendering. The fixture was read as source metadata and the test patch as declared behavior; no images were rendered or compared by this investigator.

A counterexample is a measurement recorded at two calendar dates with equal experimental error in elapsed time. Calculating error length by a fraction of absolute timestamp would yield different intervals even though the actual uncertainty relation is unchanged. Rendering a plausible vertical mark does not prove the unit or interval is scientifically appropriate. A transferable figure recipe should therefore retain source time coordinate representation, uncertainty units, error type, axis transform and any explicitly unsupported combination. Merely asserting that v4.4.0 supports date axes cannot justify every date-related uncertainty visualization. The recipient needs both rendering evidence and independently interpretable data semantics.

### 2. Layered Sankey labeling: omission and fallback change communication, not the underlying flow

The same release introduces persistent link labels in [change 7888](https://github.com/plotly/plotly.js/pull/7888/files). The inspected attribute source defaults the new link text information to none; it allows label and value selection, text templates and fallbacks. A per-link empty template entry falls back to the selected text-information setting, rather than automatically suppressing the label. Formatted value display is therefore a specific representation of an underlying link value. The associated implementation has circular, reversed and vertical mock cases. These are source-side fixtures, not an independently measured accessibility result.

A concrete test case can retain two links with the same values and endpoints while changing the labeling configuration. With no persistent text, an interaction may still expose the value through a separate channel; with a formatted template, persistent text may show a unit suffix or a rounded value. Changing a missing template entry can change what the recipient sees while the data remain byte-identical. The requirement to expose a relation must be explicit at the figure-output level; it cannot be inferred from the presence of a graph's data. Alternative textual output and assistive-technology use require a separate check. The new options alone do not imply a conformant accessible artifact or receiver acceptance.

### 3. Automatic labels: viewport state and placement order are part of the observed representation

[Change 8065](https://github.com/plotly/plotly.js/pull/8065/files) adds automatic placement and ranking of scatter labels. Its new source gathers drawn markers, fixed label positions and axis text boxes as constraints, resolves eligible automatic labels by declared rank and ordering, declines the range-slider pass and waits for MathJax text to have a measurable box before repeating placement. It can draw leader lines to displaced labels. This is a mechanism for choosing a presentation under layout constraints, not a new semantic property of the underlying data.

A useful pair of controls holds data, selected labels and figure recipe fixed while varying the viewport or font availability. A second pair holds their geometry constant while changing trace ordering or rank. Compare whether text is visible, whether its leader line identifies the intended datum, whether equivalent values are preserved in a separate textual representation, and whether a recipient can still identify the comparison. Two exports can share figure-data hashes but have different visible label placement because their rendering context is different. Conversely, unequal images may express the same intended comparison. The image comparison should be scoped to the visual criterion rather than interpreted as scientific equivalence. No benchmark or screenshot result is claimed here; the inspected source and fixtures define hypotheses that remain to be replayed.

### 4. Wrapper and renderer are distinct version objects, but a single distribution lineage

The following day Plotly.py v7.3.0 was published, with [change 5994](https://github.com/plotly/plotly.py/pull/5994/files) recording the wrapper's move from plotly.js 4.1.1 to 4.4.0. The wrapper change is an ancestor of the v7.3.0 tag. At that exact tag, [the package configuration](https://github.com/plotly/plotly.py/blob/386d31158f8da930ae60d49a07f59ec51f75a840/js/package.json#L19-L28) pins the JavaScript rendering dependency to 4.4.0. The release notes list corresponding label placement and Sankey changes; the checked partial file listing also contains generated graph-object and schema changes. The full PR has 179 changed files, of which the first 100 were retrieved; we do not assert a complete file-by-file audit of all generated derivatives.

Two version identities establish a wrapper-to-renderer relation, not two independent confirmations of the rendering features. A Python package installation does not guarantee the same loaded browser bundle, export engine, font, viewport, or interaction state. A scientific figure may be inspected from the exported artifact, a live browser view or an accessibility tree; these are separate evidence objects. For a receiver replay, record the package version, actual loaded renderer/bundle digest, figure recipe and source-data digest, runtime and export settings, then inspect each expected observable. If a published wrapper specifies the dependency but a recipient actually serves an older cached bundle, the wrapper and observed runtime identities differ. This counterexample is why both identities belong in the evidence transfer. The present review verifies source references and configuration rather than actual installed or loaded runtime.

## Longitudinal continuity | 跨期证据问题

The retained [2024 synthesis](../longitudinal/LONGITUDINAL_SYNTHESIS_2024.md) examines uncertainty and alternate representations for bounded figure types. The [2025 synthesis](../longitudinal/LONGITUDINAL_SYNTHESIS_2025.md) separates wrapper, grammar and versioned renderer. The [October 19 cross-year baseline](../longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md) and November reconstruction retain their dated source identities. December's new release relationship exposes how the evidence requirements meet: an axis input needs appropriate units, a link annotation may change what a viewer can read, placement depends on actual geometry, and the receiver needs the renderer that really interpreted the recipe. This connects evidence questions across periods without attributing a causal sequence to independent projects or generalizing about all scientific visualization.

## 中文分析 | 语义复核优先于渲染通过

十月自适应布局和图像标记对齐已经表明，原始数据不变并不保证图形呈现不变；十一月把可加载、正确解读和等效辅助表示拆开；12月10日的Altair和G2续研保持原证据截点本次追加Plotly.js与Plotly.py两个版本对象，前者是渲染机制，后者是声明接入前者的Python包装版本，两者同属一个数字分发链路，不能反复累计为互相独立的实验证明

- **时间轴与误差**：日期坐标上的误差量需要有明确时间单位，不能把自纪元起计算的绝对时间随意作为百分比或平方根误差的基准固定代码检查明确限制这两种选项；对应变更合并日期早于稳定发行日期，月度观测采用发行事件入窗而保留原合并日期测试示例可以提供将来核对悬浮信息和误差轴映射的控制条件，当前未自行渲染图片或比较输出
- **流量和标签**：桑基图的底层链路值与持续可见的文字是不同层级新配置默认不显示持续文字，允许标签、值、模板与补缺策略；空模板可能回退至其他配置，而非必然隐藏相同链路关系可以因为单位格式或替代描述不同而改变读者能看到的信息；科研验证应同时核对原始值、明示标签、显示单位及可用的等效文字，不能将图形可见当成科学正确
- **可见位置**：自动布局根据实际绘制的标记、已有文字位置、轴文字与优先级作安排，还涉及MathJax是否完成测量以及是否需要引导线以同一数据和图规改变视口或字体环境，会得到不同空间布局；保持环境不变只改变标记优先级也可能改变遮挡关系此时应分别确认标签能否读到、是否仍指向正确数据点、是否保留数值及替代描述图像字节相异可以表达相同研究意义，字节相同也不能给科学结论提供额外证据
- **包装版本与实际载入**：Plotly.py 7.3.0的固定配置明确依赖Plotly.js 4.4.0，且版本更新变更属于已发布标签的祖先；这一来源关系真实可核验，但不表明具体接收者浏览器载入了新依赖，也没有固定导出引擎、视口、字体、交互与运行时身份特别是包装库更新后仍可能加载旧缓存，不应以包装版本或生成器元数据代替实际载入后的可复核结果
- **实验设计**：固定源数据和图形配方，一次只改变日期误差类型、文字模板、布局环境或实际渲染器；分别记录输入身份、实际版本、静态输出、可见或者交互文字及等效表示通过条件应针对具体比较关系而非统一视觉分数；已保留的上游测试源和配置支持提出这些条件，不证明本仓已经执行，也不证明全部图种满足无障碍与出版要求

跨期研究结论以此收紧：科研可视化不只是输出图形，它需要能够明确表达不确定性、数据关系、展示状态与接收者能获取的信息新增两项来源是已发布版本的真实证据，源内的三个机制不是三个独立实测结果当前不主张使用量、科学有效性、浏览器一致性、正式无障碍认证或出版验收，也不将既有历史综述或本仓PR改动重新算作本月外部来源十二月和第四季度的最终结算应等实际窗口结束

## 2027-01-01 calendar-window reconciliation

December 2026 has ended in Asia/Shanghai. The [source-register successor](SOURCE_OBJECT_REGISTER.md#2027-01-01-end-window-source-reconciliation) records the actual post-close known-stream check; 5 December release objects are retained in the bounded selection. The previous month-to-date record remains unchanged at its recorded cutoff. See [Stage synthesis](STAGE_SYNTHESIS.md) for cross-Part interpretation and [review](RESEARCH_REVIEW.md#2027-01-01-post-window-documentary-review) for limits. This is not a final native monthly execution receipt.
