# Frontier Research Stage L — 2026-Q4 | Study brief

## Identity and reconstruction protocol
- Repository: `lostlight530/sci-render-kit`; first-batch research-documentation specification: `2026-09-19-first-batch`
- Stage: `L / 2026-Q4`; canonical window: `2026-10-01 through 2026-12-31`
- Record type: `LIVE_STAGE (as-of observation, not quarter close)`; research written: `2026-10-19`
- Research design: `LIVE_FRONTIER_RESEARCH + TARGETED_EVIDENCE_SYNTHESIS`
- Intended/achieved evidence coverage: `SOURCE_BOUNDED`; source cutoff `2026-10-19`; status: `IN_PROGRESS`
- **Protocol timing:** This brief documents an explicit **post-selection reconstruction protocol**, not a preregistration or a search plan recorded before the upstream events.

## Rationale and relation to previous research
Previous 2026 K Stage asked which release-state identity could be carried forward. This Stage tests a distinct 2026-Q4 object set without inheriting validation, adoption, or repository state.
At the original 2026-10-19 checkpoint the quarter was incomplete. Its initial selection was limited to published events through 2026-10-19; November and December were then outside its evidence window.

## Research questions
1. Which exact scientific communication, versioned figure/rendering state, accessibility, reproducibility, uncertainty display and publisher transfer state changed in the selected upstream records for 2026-Q4?
2. What provenance and temporal distinctions connect the source objects without making their release claims independent proof of runtime behavior?
3. What cannot be inferred about this repository from those external records?

## Scope, eligibility and research-object identity
- Include official versioned upstream software/specification release records dated within `2026-10-01` and `2026-10-19` relevant to the repository lens: scientific communication, versioned figure/rendering state, accessibility, reproducibility, uncertainty display and publisher transfer.
- Exclude future releases, prereleases when classed as stable research objects, undated marketing claims, same-origin mirrors, and unsupported downstream deployment conclusions.
- Objects are **versioned releases**; a patch, minor or major revision is a different object when it changes the stated evidence/behavior relevant to the question.
- Source and object IDs do not denote independent studies: one release may serve as one research object and one originating project source family.
- Hold cross-version equivalence, user adoption, downstream implementation and security certification for separate investigation.

## Discovery route actually used
On 2026-10-19, the investigator read the repository's existing Stage H / prior native syntheses, then inspected public GitHub Release metadata and selected release descriptions via the connected GitHub API, notably `GET /repos/{owner}/{repo}/releases?per_page=100` and selected `/releases/tags/{tag}` routes. The explicit release paths included in the Source/Object Register define the actual selection set. This does not claim historical web search on each source event date, full archive search, literature database search, or exhaustive pagination. Some release descriptions were inspected as returned snippets rather than audited in full.

## Selected Research Parts
- `L1_PLOTLYJS_V412.md` — Resize observer and responsive layout, 2026-10-05
- `L2_VEGALITE_V650.md` — Image-mark alignment correction, 2026-10-08

## Extraction dimensions and synthesis
Extract date/version, source family, release-described change, inferred evidence/provenance consequence, competing explanation, missing validation, and permitted repository-level relation. Compare *identity/evidence dimensions*, never heterogeneous release-note metrics as a controlled quantitative improvement series.

## Review and guardrails
render success != scientific validity; claim binding != entailment; uncertainty metadata != statistical validation; accessibility support != WCAG certification; checksum != independent reproduction. A same-producer methodological review is required before closed-stage conclusion; independent review and local execution are not implied.


## December 10 non-scheduled continuation / 12 月 10 日非定时续研

- Method: `TARGETED_EVIDENCE_SYNTHESIS + COMPARATIVE_TECHNICAL_STUDY`; evidence: `SOURCE_BOUNDED / AS_OF / DOCUMENTARY_ONLY`
- December observation window begins `2026-12-01T00:00:00+08:00`; evidence cutoff `2026-12-10T05:49:20Z`; Shanghai date 2026-12-10
- This dated supplement does not instantiate a new part, monthly reconstruction, monthly acceptance, scheduled task, or quarter close. The October selection and [November retrospective](MONTH_2026_11_RECONSTRUCTION.md) retain their own cutoffs

### 1. Research question / 研究问题

When an interactive chart can be rerun, what separate evidence is needed to show that its inputs and visual encoding retained their meaning? A runnable browser example is evidence about access to a reproduction path; output equivalence additionally requires checking the data parser, renderer, and artifact under pinned identities

交互图能在浏览器打开，并不回答数组与对象是否被转成字符串、缺失值是否被画成数值，以及导出后是否还是同一个论点。这里沿数据读取和图元映射两个阶段分别检查

### 2. Scope and eligibility / 范围与准入

Include stable, versioned upstream releases published within the Shanghai window that exhibit a concrete, citable input-to-figure state distinction. An included release is one object; its notes and associated project diff are same-origin evidence at different levels. Upstream merged patches older than the window are implementation context for the selected release, not December merge events. Exclude untimed demonstrations or third-party repetitions; hold measured equivalence, accessibility and downstream use

### 3. Search and selection actually performed / 实际选样

| Route | Read on | Exact retrieval and limit |
|---|---|---|
| Selected upstream release streams | 2026-12-10 | GitHub REST `GET /repos/{owner}/{repo}/releases?per_page=12` for `vega/altair` and `antvis/G2`; fixed-tag records `/releases/tags/v6.4.0` and `/releases/tags/v5.4.9`; no full historical pagination |
| Confirm implementation context | 2026-12-10 | Same providers' PR metadata and `/pulls/{number}/files`, #4205 and #7269; read the relevant loader/mark patches and tracked tests/assets; did not execute them |

[Register](SOURCE_OBJECT_REGISTER.md) and [evidence chart](EVIDENCE_CHART.md) give the admitted identities and non-inheritance boundaries. Two different publisher families are independent origins for their own artifacts, not replications of a common claim

### 4. Observations / 观察

**F-L3 — Input typing can change before a figure exists.** [Altair v6.4.0](https://github.com/vega/altair/releases/tag/v6.4.0) describes a browser-editable gallery path and ships an upstream JSON loading change. [#4205](https://github.com/vega/altair/pull/4205/files) narrows schema construction for the Arrow path to CSV/TSV/Parquet and excludes pandas object columns containing lists or dictionaries from scalar string conversion. Project tests include array/object metadata for JSON. The gallery workflow and the parser change are distinct release features; the former does not verify the latter on each gallery example

**F-L4 — A successfully drawn mark can still misrepresent missing data.** [AntV G2 v5.4.9](https://github.com/antvis/G2/releases/tag/v5.4.9) lists a null-to-unexpected-mark fix. [#7269](https://github.com/antvis/G2/pull/7269/files) adds a grouped interval fixture with null and negative values and changes coordinate treatment for an undefined interval value to use its baseline instead of the previous fallback. A tracked SVG is publisher-owned output evidence, not this repository's rerun or an independent sample of all missing-data cases

**中文要点**：Altair 的证据落在数据读取，G2 的证据落在图元编码；数组与对象不退化为标量字符串，和缺测值不被画成某个数字，是两个不同的验收项。同一浏览器能打开两份示例，也不能在这两条不同运行线上推导速度、质量或无障碍能力的优劣

### 5. Counterevidence and negative space / 反证与缺口

A stable shape or an identical screenshot need not detect input coercion in fields not used by the displayed encodings. A type-preserving reader can still deliver a misleading chart when the mark stage gives missing values visible numeric meaning. Conversely, Altair's loader change does not imply a render defect in any named chart; the G2 fixture does not establish typed-loader fidelity. The reviewed routes supplied no common dataset, before/after execution receipts, accessibility tree, independent replication, or file transfer acceptance. No claim is made about sources outside those routes

### 6. Bounded interpretation and next discriminator / 结论及复验条件

For a defensible figure handoff, capture **(1)** input byte identity and typed parse assertions, **(2)** chart spec, compiler/renderer and browser versions, **(3)** expected mark counts and missing-value behavior on a control case, and **(4)** separately checked artifact/readout evidence for the representation shipped. Three controls for a later run: nested array/object vs scalar string, absent/null vs numeric zero, and negative value vs baseline. Keep a control that genuinely should draw a mark; removing every mark would otherwise appear to pass a null-only negative check

两条官方发布说明可支持上述证据设计，不能证明这些检查已执行，也不能证明 `sci-render-kit` 增加了功能、可访问性合规、或图里的科研论断获得验证。下一次若要升级结论，应在锁定工具版本及固定输入上实际保存断言输出和成图，再让另一验证者复跑

### 7. Responsibility and status / 责任与状态

See [contributor record](CONTRIBUTOR_STATEMENT.md) and [same-producer review](RESEARCH_REVIEW.md). No local render, browser run, cross-backend benchmark, accessibility assessment, site deployment, or Stage close was performed

### Carry-forward from the 2024–2026 line / 跨年承接

The [October 19 longitudinal snapshot](../longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md) remains frozen. The [November retrospective](MONTH_2026_11_RECONSTRUCTION.md) extends the comparison to distribution contracts, visual interpretation and readable handoff. December adds two checkpoints before a visual artifact can support the same claim: structured input must reach the compiler without silent type conversion, and its mapping into visible geometry must preserve missingness. This is a comparison of evidence requirements over time, not a causal story about a single renderer or a performance trend

11 月把分发、视觉语义和无障碍交付拆开了；12 月这两个例子把问题往前追了一层。同一份规范与画布尺寸都可能掩盖数值在读取时的变化；反过来，数据读对也不保证缺测值没有被画成柱子。下一次交接应同时给出输入快照、类型断言、图元或摘要预期、以及实际交付表示的独立检查

## December 27 bounded successor scope

The historical original protocol and Dec10 supplement remain unchanged. Extend the documentary sub-study from its previous actual source cutoff `2026-12-10T05:49:20Z` UTC to `2026-12-27T03:01:25.529Z` UTC (December 27 Shanghai, partial day). Reuse the Stage question on unit semantics, label placement and wrapper/renderer distribution with the fixed known-source release lists documented in the [December month-to-date study](MONTH_2026_12_RECONSTRUCTION.md). This is post-selection source-bounded reconstruction, not a preregistration, scheduled execution or exhaustive ecosystem study. The 2 new version objects and prior 2 December objects retain their own identities and source-family boundaries. Read the updated [source register](SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register), [comparison chart](EVIDENCE_CHART.md#december-27-comparison), and [review](RESEARCH_REVIEW.md#december-27-documentary-self-review). Eligibility excludes unsupported future events and treats related constituent changes as context rather than additional releases. The status remains `IN_PROGRESS / MONTH_OPEN / QUARTER_OPEN`; closing the month or Stage requires the actual cutoff and its applicable evidence, not this edit.

## December 30 bounded additional Part — no Stage synthesis

[L3 recipient evidence boundaries](L3_RECIPIENT_EVIDENCE_BOUNDARIES_AS_OF_2026-12-30.md) compares failure loci across the already-retained October/November/December evidence and re-reads eight exact known publisher release records plus the November W3C charter. It uses the existing Dec27 actual source cutoff, not a new release-event census. November objects remain contextual; no new release is admitted to the Stage register. This distinct comparative Part follows the first-batch Part template; its proposed documentary analysis remains IN_PROGRESS and does not supersede L1/L2 or earlier reviews. Stage and December remain OPEN; canonical synthesis and final handoff are withheld.

## 2027-01-01 post-window protocol

The calendar window ended at 2026-12-31T16:00:00Z. The [source-register reconciliation](SOURCE_OBJECT_REGISTER.md#2027-01-01-end-window-source-reconciliation) specifies the actual successor retrieval, retaining the original protocol and selection cutoffs. The existing Parts contain bounded analytical conclusions and explicitly separate unresolved runtime/recipient questions; they are sufficient for a partial documentary synthesis, not complete empirical research. See [Stage synthesis](STAGE_SYNTHESIS.md) and [post-window review](RESEARCH_REVIEW.md#2027-01-01-post-window-documentary-review).
