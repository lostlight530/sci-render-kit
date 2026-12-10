# 2026 年 11 月｜全球科研图形如何渲染、解读与交付 / Global scientific visualization and communication

## Time and method identity | 时间、方法与身份

- Repository / 仓库: `lostlight530/sci-render-kit`; related stage / 关联阶段: `L / 2026-Q4`
- Historical window / 事件窗: `2026-11-01 00:00:00 ≤ t < 2026-12-01 00:00:00 Asia/Shanghai`（UTC+08:00）；事件按可核验的公开发布时间或 Git 合并时间入窗，不按文件日期推断执行
- Reconstructed / 实际重建日期: `2026-12-07`; fixed inspection base / 查验基线: [`4714e5352b0e12881d41389df464440ac6b88e98`](https://github.com/lostlight530/sci-render-kit/commit/4714e5352b0e12881d41389df464440ac6b88e98)
- Record type / 记录类型: `RETROSPECTIVE / SOURCE_BOUNDED`，不是当月原生执行、D30 终态审计、自然月正式结算、Stage L 收口或对既有状态的更正
- Method / 核验方法: inspect first-parent main history in the fixed window, select merged diffs and retained owner records, and compare with original publisher releases and a standards-body charter on distribution, visual semantics and accessible handoff / 读取当期主线第一父链，选取合并差分及保留记录，另以发布者版本和标准组织章程比较分发、视觉语义及无障碍交付
- The first-parent Git window contains 98 commits by committer time; this is neither the PR count nor the number of research executions. Selection is not an exhaustive literature, software release or runtime survey
- 按提交者时间筛选，第一父链有 98 个提交；它不是 PR 数，也不是研究执行次数。本文的选样不代表穷尽文献、版本发布或运行状态
- Editorial revision / 本次修订: `2026-12-10` (Asia/Shanghai); selected international original sources lead the narrative; repository history is comparison only / 国际公开一手来源为主，本仓历史仅作对照；不改变 11 月事件窗、10 月阶段登记或历史执行状态

## 全球科研可视化与无障碍 / Global scientific visualization and accessibility

### 11 月 5 日｜W3C：画出来与被辅助技术读到是两回事

[W3C SVG 工作组章程](https://www.w3.org/2026/11/svgwg-charter.html)从 11 月 5 日生效，列明 SVG Accessibility API Mappings 的工作，关注图表等 SVG 内容怎样向辅助技术暴露语义。章程和所列草案不是新发布的正式标准，也不是对任何现有图的验收。对于同一张科研图，SVG 能显示、浏览器能暴露名称与描述、读者能完成比较任务，是三个不同的检查

The [W3C SVG Working Group charter](https://www.w3.org/2026/11/svgwg-charter.html), effective November 5, identifies accessibility mappings for SVG graphics such as charts. A charter and its listed draft neither establish a newly finalized standard nor certify a figure. Visible pixels, names and descriptions exposed through the browser, and a reader's ability to perform the intended comparison require separate checks

## Thesis | 主线：从输出可见到可解释、可交接

October's selected cases showed that host resizing and compiler alignment can change a figure without a change to the data. The November evidence adds two distinct gates: the bytes the repository actually delivered must stay traceable, and the downstream form must retain the information needed to interpret the figure. A visually successful export satisfies neither gate by itself

10 月选样说明，宿主布局和编译器对齐行为可以在数据不变时改变图形。11 月增加了两个独立关口：仓库实际交付的文件须能追溯，接收方还须获得足以解释图形的内容。图画出来了，并不自动跨过其中任何一道关口

## Selected publisher evidence | 选定的上游一手证据

### 2026-11-06 Shanghai — Observable Plot v0.6.19 | 分发契约与 API 类型

- **Source / 来源:** [Observable Plot v0.6.19 release](https://github.com/observablehq/plot/releases/tag/v0.6.19), published / 发布时间 `2026-11-05T22:27:53Z`（上海 11 月 6 日）
- **Publisher statement:** The release records fixes to package exports and typing for a null scale transform, plus documentation of frame anchors
- **发布者声明：**该版本修正包的 exports 与空比例尺变换的类型声明，并补充 frame anchor 文档
- **Inference:** Distribution entry points, type contracts and visual configuration have separate identities. A pinned package, resolved entry point and receiver environment are better replay inputs than a package name alone. A packaging correction does not imply any change to the HTML wrapper's treatment of author-supplied descriptions
- **限定解释：**分发入口、类型契约、视觉配置各有身份。仅记包名不足以回放，还要保留解析到的入口、精确版本与接收环境。包分发修复不证明本仓 HTML 包装层的作者长描述已经被交付
- **Unknown / 未验证:** No November local execution of this release is asserted; no dependency upgrade or proof of rendering/accessibility equivalence / 不声称 11 月在本仓执行过此版本，不据此升级依赖，也不推断版本间渲染或无障碍等价

### 2026-11-28 Shanghai — Plotly.js v4.3.1 | 可视语义不等于数据不变

- **Source / 来源:** [Plotly.js v4.3.1 release](https://github.com/plotly/plotly.js/releases/tag/v4.3.1), published / 发布时间 `2026-11-28T00:09:39Z`
- **Publisher statement:** The release reports fixes to vertical Sankey node positioning, category-hover content and overlapping axis range breaks; this reconstruction selects those examples because the interpreted relationship, hovered value or visible interval may change without the input bytes changing
- **发布者声明：**该版本修复垂直 Sankey 节点位置、分类轴悬停内容与重叠的轴区间断点；选取这三项，是因为即使数据字节不变，也可能改变读者看到的关系、数值或可见时间段
- **Inference:** A useful future comparison fixes spec, data, renderer version, viewport and interaction state, then checks exact rendered/interaction expectations instead of treating file creation or pixel similarity alone as semantic equivalence
- **限定解释：**后续若做比较，应固定图规、数据、渲染器版本、视口和交互状态，再对明确的图形或交互预期复核；不能把生成文件或像素相似当成语义等价
- **Unknown / 未验证:** Different renderer family from Observable Plot; no local deployment, cross-backend parity, end-user effect or independent reproduction is inferred from this release / 两者是不同渲染器家族；不从发行说明推断本仓采用、跨后端一致、真实用户影响或独立复现

### 从十月到十一月｜图形交付的三种故障

十月的 Plotly.js 缩放观察与 Vega-Lite 图像标记对齐案例说明，数据没变，布局仍会改变图的读法。十一月，Observable Plot 先给出一个**分发层**反例：导出入口变了，不代表视觉或无障碍变了；Plotly.js 则给出**解释层**反例：Sankey 节点位置、悬停值与轴区间修正能改变读者从图里取得的关系；W3C 的工作再提醒还有**可达层**，即这些信息能否由不同用户读取。三个层次不应靠一次截图或单个文件摘要验收

October's Plotly.js resize case and Vega-Lite image-alignment case showed that unchanged inputs can yield a different reading. November adds three ways to audit a deliverable: the loadable entry point in Observable Plot, the positions or values a reader can see in Plotly.js, and the information a person can obtain through accessible output. Pin the shipped asset, check the intended visual or interaction result, and inspect the accessible representation as distinct outcomes

## Longitudinal continuity

**2024 年至 2026 年 11 月 / 2024 to November 2026** · Added / 增补 `2026-12-10` Asia/Shanghai. This is a forward comparison against the [October 19 cross-year baseline](../longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md), not a change to its cutoff or a Stage L close / 接续十月十九日跨年截面，不改变原档截止点，不结算 L 阶段

**研究问题 / Question:** 怎样确认一张科研图不仅能显示，还把研究者意图表达的关系、区间和不确定性传给接收方？ / What would show that a figure preserves its intended comparison for a recipient?

**2024 · 让信息可以换一种方式读取 / Make an alternative representation inspectable.** [Chart4Blind 初版论文](https://arxiv.org/abs/2403.06693v1)以位图折线图为对象，研究如何转为可向屏幕阅读器和触觉媒介呈现的 SVG；[2024 年综述](../longitudinal/LONGITUDINAL_SYNTHESIS_2024.md)把这一问题放在图形证据与不确定性表达旁。研究特定图种不等于任意科研图都能无损转换，画面相似也不能说明替代表示传达了同一信息

[Chart4Blind v1](https://arxiv.org/abs/2403.06693v1) studies an alternative representation for bitmap line charts. It is a bounded case for asking which values and relationships are recoverable, not evidence that arbitrary scientific figures can be converted faithfully

**2025 · 把绘图库、图规和实际渲染器分开 / Identify the wrapper, grammar and renderer separately.** [Altair 6.0.0](https://github.com/vega/altair/releases/tag/v6.0.0)发布说明明确其编译目标是 Vega-Lite 6.1.0；[2025 年综述](../longitudinal/LONGITUDINAL_SYNTHESIS_2025.md)把这类依存关系与浏览器导出、后端和交互状态一同辨认。包装库版本可以帮助定位生成路径，无法单独保证浏览器解释一致

[Altair 6.0.0](https://github.com/vega/altair/releases/tag/v6.0.0) records an exact Vega-Lite compilation target. That helps trace how the specification was produced, but doesn't fix the browser, interaction state or accessible representation that a recipient experiences

**2026 年 10→11 月 · 分立三道验收 / Test three independent outcomes.** 十月的自适应布局与标记对齐案例已说明数据不变、呈现却能改变。十一月可进一步逐层问：包能否加载、读者通过轴和悬停读到的关系是否正确、辅助技术能否取得关键名称和描述。以一张固定数据与图规的图为例，可分别记录加载的字节、特定交互状态下显示的值和可访问性树。如果屏幕上数值正确而辅助技术没有等效描述，渲染检查仍可通过，但可达性检查没有通过

October's layout and alignment cases showed why unchanged data does not guarantee unchanged interpretation. November's releases and charter let the analysis distinguish a loadable artifact, a semantically correct reading, and a usable alternative. A fixed recipe can be compared at all three levels. This is a testable distinction, not evidence of browser parity, publisher acceptance or accessibility certification

跨期叙事追踪的是证据问题，不暗示这些外部项目彼此导致变化，也不代表全域普及 / This follows an evidence question across periods, not a causal chain between projects or a claim of field-wide adoption

## Repository comparison | 本仓对照

| Shanghai date / 日期 | Retained event / 已交付事件 | Evidentiary significance and limit / 证据价值与边界 |
|---|---|---|
| 11-05 | [#211](https://github.com/lostlight530/sci-render-kit/pull/211), merge `a35eb182477afb06a58e832fad4102ccc2147ff4` | Aligns the final render-manifest identity with figure evidence and keeps the accessibility profile stable / 统一最终渲染清单身份与图形证据，保持无障碍格式标识稳定；文件身份一致不代表科学声明成立 |
| 11-15–17 | [#252](https://github.com/lostlight530/sci-render-kit/pull/252), [#255](https://github.com/lostlight530/sci-render-kit/pull/255) | A reconciled negative-case method and a bilingual figure handoff make interpretation and exclusions reviewable / 负例方法和双语交接让解释与排除条件可复核；维护文档不构成新的用户研究或出版验收 |
| 11-25 | [#279](https://github.com/lostlight530/sci-render-kit/pull/279), merge `0d16ee28d20c840b4c1e267e9c1cdea7e72cad8e` | Stages Matplotlib files using exclusively created temporaries; adapter/base diffs and integration tests are retained / Matplotlib 改为独占临时文件暂存；保留适配器、基础实现和集成测试，不将路径修正当成科学验证 |
| 11-26 | [#283](https://github.com/lostlight530/sci-render-kit/pull/283), merge `436992cc67eff0145af393dedc73220c0ced4e4a` | Rejects lossy claim-reference and inference shapes at the communication boundary; prevents inputs being silently interpreted as something weaker / 明确拒绝会丢失声明引用或推断含义的结构，避免传入信息被悄然降格；拒绝无效输入不证明接受的声明为真 |
| 11-30 08:20:35 | [#293](https://github.com/lostlight530/sci-render-kit/pull/293), merge `a5369628295eadcc6fccfbf0ad2c44bdf1dcc9b6` | October–November maintenance reconciliation was recorded as-of the morning cutoff, not the end of the calendar month / 10–11 月对账是当日早间截面，不是自然月全日结算 |
| 11-30 10:37:41–11:51:00 | [#295](https://github.com/lostlight530/sci-render-kit/pull/295), [#297](https://github.com/lostlight530/sci-render-kit/pull/297), [#298](https://github.com/lostlight530/sci-render-kit/pull/298) | Original A2 strengthens documentary custody; later routing and the periodic delivery receipt keep D7/D10/D14 with their original scopes and cutoffs / 原始 A2 补强书面证据归属；后继导航与周期交付回执保留 D7/D10/D14 的原始截止点，不补算新的原生执行 |
| 11-30 17:05:58–19:01:54 | [#299](https://github.com/lostlight530/sci-render-kit/pull/299), [#300](https://github.com/lostlight530/sci-render-kit/pull/300) | Dependency errors and cross-platform interpreter selection were corrected; a separate cloud acceptance recorded scoped delivery and retention, with main checks `NOT_OBSERVED`, not CI PASS / 修正依赖错误及跨平台解释器选择；另一次云端验收仅核验交付与保留，main 检查为未观测，不能写 CI 通过 |

## What a recipient can actually check | 接收方能复核什么

Evidence links rechecked on December 9, 2026 / 2026 年 12 月 9 日回读证据链接

- **November 5 — two artifact paths, not two proofs of rendering.** [#212](https://github.com/lostlight530/sci-render-kit/pull/212) retained Observable's default online Plot `0.6.17` path and added a separate HTML path for caller-supplied D3 and Plot bundles. The offline export records the staged bytes' hashes. The [exact-head Actions run](https://github.com/lostlight530/sci-render-kit/actions/runs/41974802293) passed both the Matplotlib integration and offline Node packaging checks. Matplotlib produced a PNG and checked the final sidecar digest; Observable's dummy-bundle fixture checked packaging and local references, not actual browser rendering or the origin/version of a recipient's bundles
- **11 月 5 日——两条产物路径，不是两份渲染证明。** #212 保留 Observable 默认联网加载 Plot `0.6.17` 的路径，另增由调用方提供 D3 和 Plot 文件的 HTML 选项，并记录交付字节的哈希。对应 Actions 中，Matplotlib 集成检查生成 PNG 并核验最终旁车摘要；Observable 用占位文件验证打包和本地引用，没有验证真实浏览器渲染，也不证明收件人所用库的来源或版本
- **November 18–26 — preserve the record first, then preserve its meaning.** [#258](https://github.com/lostlight530/sci-render-kit/pull/258), merged as `8f43a280032ff49c5c111f575a0577bcc84ce114`, adds evidence-writing safeguards and a preservation regression; its [exact-head run](https://github.com/lostlight530/sci-render-kit/actions/runs/44236116460) passed. #279 extends the staging discipline to the Matplotlib backend, while #283 addresses a different failure: a byte-identifiable JSON document may still encode a malformed claim reference or inference flag. Stable output identity and faithful transfer of declared fields are therefore separate checks
- **11 月 18–26 日——先守住记录，再守住含义。** #258 的独立暂存与回归测试关注写入过程是否保留既有文件，#279 把这类保护延伸到 Matplotlib 后端；#283 处理的是另一层问题，即便 JSON 能按字节追溯，声明引用或推断标记仍可能不符合交接契约。收件人需要分别核对产物身份和声明字段，任一检查都不能替另一项，更不等于科研结论成立

以上沿用原合并差分和当期 Actions 回执，不增加 11 月执行次数；上游 Plot `0.6.19` 的发布记录也不是本仓升级到该版本的证据 / These are readings of the original merged diffs and November Actions receipts, not additional November executions. The upstream Plot `0.6.19` release does not establish a repository upgrade

## Evidence delta and month-to-quarter relation | 证据变化与季度关系

- **Strengthened / 增强：**Exact artifact identity, validity checks at the communication boundary and preserved retention receipts make a handoff more inspectable / 文件身份、传播边界输入校验和保留回执增强了交接的可复核性
- **Not strengthened / 未增强：**A validator cannot establish entailment, calibrated uncertainty, scientific validity, browser/assistive-technology equivalence, publisher acceptance or independent reproduction / 校验器无法证明论证蕴含、误差校准、科学正确、浏览器或辅助技术等价、出版认可或独立复现
- **Counterexample to promotion / 不晋升的反例：**The [original November A2](../annotations/2026-11-30_A2_MONTH_RELATION.md) records a blocked checkout and explicitly did not execute the native checker, full suite, CLI or renderer. Its evidence can be inherited only as bounded documentary evidence, regardless of later delivery acceptance / 原始 A2 明确记录检出受阻及原生检查、全套测试、CLI、渲染器未执行；后来交付验收也不能把这份 A2 提升为运行证据
- **Audit timing / 审计时钟：**The [periodic delivery receipt](../../../historical-audits/01-corrections-and-errata/2026-11-30--periodic-delivery-and-cutoff--reconciliation.md) verifies retained files for D7/D10/D14. D10 and D14 are explicitly AS_OF, and this evidence cannot establish D30 or natural-month closure / 周期交付回执核验 D7/D10/D14 文件保留，D10 与 D14 明确为截面，不据此认定 D30 或自然月关闭
- **Preservation / 保留：**The [original October reconstruction](MONTH_2026_10_RECONSTRUCTION.md) and [Stage L protocol](STAGE_BRIEF.md) keep the October source cutoff and original object selection. The two November publisher records are additional retrospective context, not backdated October Stage objects. Stage L remains `IN_PROGRESS` / 10 月原始重建与 Stage L 保持原始截止及选样；11 月两项上游证据是另列的回顾材料，不倒填进 10 月对象；Stage L 仍在进行
- **Next validation / 下次验证：**Use one fixed recipe/data set, pin the relevant renderer and runtime, record artifacts and viewport/interaction context, and test visual interpretation, equivalent text and receiver acceptance as separate outcomes. This is a proposed protocol, not a November receipt. Any December implementation/validation has December attribution / 固定一套配方与数据，锁定对应渲染器和运行时，保留产物、视口与交互上下文，分别核验图形语义、等效文字及接收方结果；这是后续方案，不是 11 月执行回执，任何 12 月代码或测试均归属 12 月
