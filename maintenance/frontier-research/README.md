# Frontier Research Documentation

**Repository:** `lostlight530/sci-render-kit`  
**Research layer:** longitudinal frontier research / non-normative to runtime  
**First-batch specification:** 2026-09-19  
**Default stage horizon:** one three-month research stage  
**Primary specification:** [FIRST_BATCH_SPECIFICATION.md](FIRST_BATCH_SPECIFICATION.md)

## Research, not a maintenance log

This directory contains research artifacts. Its purpose is to formulate questions, collect and discriminate evidence, preserve counterevidence, analyse change, synthesize findings, and support longitudinal interpretation.

The directory lives under `maintenance/` because frontier research must remain governable, dated, reviewable, and recoverable alongside repository maintenance. That location does **not** turn the contents into activity logs.

```text
research artifact != activity log
search record != research conclusion
source register != source-count metric
stage index != stage synthesis
stage close != final truth
```

No template has a target word count. Do not simplify a research structure merely to reduce tokens, file size, or review effort. Omit a section only when it is genuinely not applicable and state why.

## Repository research lens

This repository studies external research-engineering developments through: **scientific communication, figure evidence, claim binding, uncertainty expression, reproducibility context, accessibility intent, publisher-target workflows, and communication transfer.**

## First-batch document family

- [STAGE_BRIEF_TEMPLATE.md](STAGE_BRIEF_TEMPLATE.md) — research protocol / study design for a three-month stage
- [RESEARCH_PART_TEMPLATE.md](RESEARCH_PART_TEMPLATE.md) — one independently inspectable research question or bounded sub-study
- [SOURCE_OBJECT_REGISTER_TEMPLATE.md](SOURCE_OBJECT_REGISTER_TEMPLATE.md) — distinguishes research objects/events from the sources that report them
- [EVIDENCE_CHART_TEMPLATE.md](EVIDENCE_CHART_TEMPLATE.md) — structured extraction/charting across selected evidence
- [STAGE_SYNTHESIS_TEMPLATE.md](STAGE_SYNTHESIS_TEMPLATE.md) — whole-stage interpretation built from completed research parts
- [LONGITUDINAL_INDEX_TEMPLATE.md](LONGITUDINAL_INDEX_TEMPLATE.md) — chronology and routing across stages; not a research conclusion
- [LONGITUDINAL_SYNTHESIS_TEMPLATE.md](LONGITUDINAL_SYNTHESIS_TEMPLATE.md) — research across multiple stages
- [CORRECTION_RECONCILIATION_TEMPLATE.md](CORRECTION_RECONCILIATION_TEMPLATE.md) — forward correction without silent history rewrite
- [STAGE_HANDOFF_TEMPLATE.md](STAGE_HANDOFF_TEMPLATE.md) — bounded export to cross-repository/L3 synthesis without authority transfer
- [CONTRIBUTOR_STATEMENT_TEMPLATE.md](CONTRIBUTOR_STATEMENT_TEMPLATE.md) — research responsibility and contribution attribution separated from tool provenance
- [RESEARCH_REVIEW_TEMPLATE.md](RESEARCH_REVIEW_TEMPLATE.md) — method/evidence/synthesis review, including reviewer-independence status

## External method calibration

The first-batch specification was calibrated on 2026-09-19 against current public research-method guidance. These are informative precedents, not compliance claims:

- OSF Projects / Components — modular research organization and separately configurable components: https://help.osf.io/article/353-welcome-to-projects
- OSF preregistration/update guidance — timestamped plans and transparent later updates: https://help.osf.io/article/626-simplifying-the-preregistration-process and https://help.osf.io/article/330-welcome-to-registrations
- Cochrane Handbook Chapter 4 — planned searching, documented searches, source selection, and distinction between a study and multiple reports: https://training.cochrane.org/handbook/current/chapter-04
- PRISMA-Search (PRISMA-S) — reporting guidance for literature searches, including information sources, search strategies, limits, dates, and record-management transparency: https://www.prisma-statement.org/prisma-search
- PRISMA-ScR — explicit objectives, eligibility, sources, charting methods, results, limitations, and conclusions for scoping reviews: https://www.prisma-statement.org/scoping
- JBI Manual for Evidence Synthesis, Scoping Reviews — protocol, aligned questions/eligibility, searching, selection, extraction/charting, analysis, presentation, and summary: https://jbi-global-wiki.refined.site/space/MANUAL/355862497/10.%2BScoping%2Breviews%C2%A0
- W3C PROV — provenance as relations among entities, activities, and responsible agents: https://www.w3.org/TR/prov-overview/ and https://www.w3.org/TR/prov-primer/
- RO-Crate 1.3 — research-object metadata and provenance for creation/update actions: https://www.researchobject.org/ro-crate/specification/1.3/
- CRediT — contributor-role transparency; roles are contribution descriptors, not authorship rules: https://credit.niso.org/
- The Turing Way Research Compendia — keeping digital research parts together while separating methods/data/output and preserving a clear research structure: https://book.the-turing-way.org/reproducible-research/compendia/
- Cochrane living-review guidance — update frequency, update triggers, and method-review decisions should be explicit when a research product is maintained over time: https://www.cochrane.org/learn/courses-and-resources/interactive-learning/module-14-conducting-living-systematic-reviews

### Explicit non-claims

```text
three-month stage != external standard
this research family != PRISMA compliance
this research family != JBI scoping-review compliance
this research family != Cochrane systematic review
web search != exhaustive literature search
structured documentation != scientific validity
source count != evidence quality
```

## Repository-specific hard boundaries

- `render success != scientific validity`
- `claim binding != entailment`
- `uncertainty metadata != statistical validation`
- `publisher profile/alignment != acceptance`
- `accessibility support != WCAG certification`
- `checksum != independent reproduction`
- `communication transfer != inherited authority`

These remain in force in every retrospective, live, longitudinal, correction, handoff, and review artifact.

## Versioning rule

Every instantiated stage records the specification/template version it used. Later template improvements do not retroactively change the method used by an earlier stage. Substantive historical corrections are additive and use correction/reconciliation records.

See [FIRST_BATCH_SPECIFICATION.md](FIRST_BATCH_SPECIFICATION.md) for the complete artifact relationships, completion rules, and authority boundaries.

<a id="stage-research-history"></a>
## A–L research history / A–L 阶段研究脉络

Read this as a guide to the recorded research, not a list of repository releases or independent reproductions. A–K link to their archived syntheses; L now links to the post-calendar partial synthesis, with its original brief retained. The 35 historical monthly reconstructions through November and the open December month-to-date record, source registers, reviews, and cross-year syntheses remain separately dated in the [longitudinal index](LONGITUDINAL_INDEX.md)

这是研究脉络导读，不是本仓发布日志，也不代表独立复现实验。A–K 指向已归档的综合，L 指向跨年后有边界的综合，原简报保留；截至 11 月的 35 份月度重建、选源、评审和跨年综合在[纵向索引](LONGITUDINAL_INDEX.md)保留各自日期

| Stage / 阶段 | What it records / 记录重点 | Status / 状态 |
| --- | --- | --- |
| [A · 2024-Q1](stage-a-2024-q1/STAGE_SYNTHESIS.md) | Four evidence layers: source, encoding, rendering and communication / 四层图形证据：来源、编码、渲染与传播 | Archived synthesis / 已归档综合 |
| [B · 2024-Q2](stage-b-2024-q2/STAGE_SYNTHESIS.md) | Versioned visual semantics, alternate access and invalid data / 版本化视觉语义、替代访问方式与无效数据 | Archived synthesis / 已归档综合 |
| [C · 2024-Q3](stage-c-2024-q3/STAGE_SYNTHESIS.md) | Reactive state, renderer binding and audience-specific accessibility / 响应式状态、渲染器绑定与受众相关的无障碍 | Archived synthesis / 已归档综合 |
| [D · 2024-Q4](stage-d-2024-q4/STAGE_SYNTHESIS.md) | Time-varying interaction, color and screen-reader presentation / 随时间变化的交互、颜色与屏幕阅读器呈现 | Archived synthesis / 已归档综合 |
| [E · 2025-Q1](stage-e-2025-q1/STAGE_SYNTHESIS.md) | Plotly, Matplotlib and Vega-Lite renderer/version identity / Plotly、Matplotlib 与 Vega-Lite 的渲染及版本身份 | Archived synthesis / 已归档综合 |
| [F · 2025-Q2](stage-f-2025-q2/STAGE_SYNTHESIS.md) | Wrapper migration, backend stabilization and delivery metadata / 包装器迁移、后端修复与交付元数据 | Archived synthesis / 已归档综合 |
| [G · 2025-Q3](stage-g-2025-q3/STAGE_SYNTHESIS.md) | Wheel targets, browser export and tooltip semantics / Wheel 目标环境、浏览器导出与提示框语义 | Archived synthesis / 已归档综合 |
| [H · 2025-Q4](stage-h-2025-q4/STAGE_SYNTHESIS.md) | Dependency floors, Plotly.js binding and Altair rerun stability / 依赖下限、Plotly.js 绑定与 Altair 重跑稳定性 | Archived synthesis / 已归档综合 |
| [I · 2026-Q1](stage-i-2026-q1/STAGE_SYNTHESIS.md) | Vega-Lite tooltips and legends, Plotly interaction and export / Vega-Lite 提示框与图例、Plotly 交互与导出 | Archived synthesis / 已归档综合 |
| [J · 2026-Q2](stage-j-2026-q2/STAGE_SYNTHESIS.md) | Axis bounds, multilingual text layout and selection identity / 轴边界、多语排版与选择状态身份 | Archived synthesis / 已归档综合 |
| [K · 2026-Q3](stage-k-2026-q3/STAGE_SYNTHESIS.md) | Patch-level layout fixes, exporter migration and PDF clipping / 补丁级布局修正、导出器迁移与 PDF 裁切 | Archived synthesis / 已归档综合 |
| [L · 2026-Q4](stage-l-2026-q4/STAGE_SYNTHESIS.md) | Plotly.js, Vega-Lite, Altair and G2: figure meaning across handoff / Plotly.js、Vega-Lite、Altair 与 G2：交付前后图形语义 | Calendar closed; bounded documentary partial / 日历关闭，研究仍有边界 |

## Dated annual and cross-year synthesis route (2026-10-19)

The hierarchy is category-aware Research Parts within a three-month Stage, fed by dated month reconstructions; annual and cross-year syntheses compare mature Stages. Annual synthesis is not a separate Stage or evidence of new renderer execution.

- [2025 annual synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2025.md) — native E–H quarterly owners and twelve month reconstructions, `SOURCE_BOUNDED`.
- [2024 through 2025-Q4 synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q4.md) — additive Stage-H longitudinal coverage; earlier A→G synthesis retained.
- Preserve Stage H December's bounded `NO_SELECTED_OBJECT`; do not infer absent scientific activity globally.
- The distinct A2-owned `LONGITUDINAL_INDEX.md` is not rewritten by these secondary interpretations. At that earlier observation 2026 Stage I remained `NOT_EVIDENCED`; the later native continuation below establishes documentary presence.

## Native 2026 research continuation (dated 2026-10-19)

Subject-specific Research Parts **within** each quarter remain distinct from monthly chronology and the annual/cross-year synthesis layers. Stage I/J/K are retrospective, `SOURCE_BOUNDED` native documentary research, not independent experiments; Stage L remains open for 2026-Q4. October 19 is the source cutoff of the original Stage Brief, not the end of the stage; the separately dated November reconstruction below is retrospective, not an extension of that original observation or a quarter close.

- [Stage I / 2026-Q1](stage-i-2026-q1/STAGE_SYNTHESIS.md) · [Stage J / 2026-Q2](stage-j-2026-q2/STAGE_SYNTHESIS.md) · [Stage K / 2026-Q3](stage-k-2026-q3/STAGE_SYNTHESIS.md)
- [Stage L / Q4 OPEN brief](stage-l-2026-q4/STAGE_BRIEF.md) · [October reconstruction](stage-l-2026-q4/MONTH_2026_10_RECONSTRUCTION.md) · [November retrospective / 11 月回顾](stage-l-2026-q4/MONTH_2026_11_RECONSTRUCTION.md) (2026-12-07 reconstruction; not a stage or calendar-month close) · [2024–2026 continuity / 跨年承接](stage-l-2026-q4/MONTH_2026_11_RECONSTRUCTION.md#longitudinal-continuity)
- [2026 year-to-date longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-10-19.md)
- [2024 to 2026 year-to-date cross-year synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md)
- [2026-10-19 stage-registry/index reconciliation](corrections/RECONCILIATION_2026-10-19_STAGE_I_TO_L.md)

Earlier index assertions `Stage I NOT_EVIDENCED` are **historical observations at their own as-of time**; this dated research adds new native artifacts but does not retroactively claim previously executed Stage I runs. `Source release announcement != repository execution`, `same-producer review != independent validation`, `Q4 month != completed quarter`.

### December 10 continuation / 12 月 10 日续研

- [Stage L December 10 supplement / 输入语义与图形重演](stage-l-2026-q4/STAGE_BRIEF.md)
- [Object/source register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md) · [Evidence chart](stage-l-2026-q4/EVIDENCE_CHART.md) · [Review](stage-l-2026-q4/RESEARCH_REVIEW.md)
- Non-scheduled, `SOURCE_BOUNDED`; no change to the frozen October 19 selection or quarterly/annual closure status

## 2026 Plotly wrapper supplementary release evidence (2026-10-19)

- [Additional January and September Plotly.py release records](annotations/expansion/2026-10-19_STAGE_I_K_PLOTLY_WRAPPER_SOURCE_DELTA.md) — wrapper/template, dtype and conversion identity beyond the original Stage I/K selected sources; preserves original month/Stage owners without a silent method change.

## 2026 documentary release/route audit (2026-10-19)

- [Stage I–L upstream release identity and source hierarchy audit](annotations/2026-10-19_STAGE_I_L_PRIMARY_RELEASE_AND_STRUCTURE_AUDIT.md) — 14/14 tagged release dates, 39/39 key routes, Stage L/year remain open, 2024–2025 Stage paths unchanged since annual baseline. Same-producer source/structure check only; no render replay, accessibility certification or independent scientific validation.

## 2026-10-26 current independent maintenance routing

The dated 2026-10-19 research and source-selection sections above remain historical as-of records; **they are not an assertion that Stage L ended on October 19**. For the latest merged October evidence custody, start with these existing owner files, not a newly invented Stage or a parallel research series:

- [2026-10-26 A1 — Stage A–L exact source custody](annotations/2026-10-26_A1_STAGE_SOURCE_CUSTODY.md) (merged [PR #178](https://github.com/lostlight530/sci-render-kit/pull/178)): **October 1–25** source/object inventory and inherited evidence boundaries.
- [2026-10-26 A2 — Stage month/source/runtime relation](annotations/2026-10-26_A2_STAGE_MONTH_RELATION.md) (merged [PR #179](https://github.com/lostlight530/sci-render-kit/pull/179)): **October 1–26**, after the ten-repository A1 merge barrier, including current source changes and explicit non-execution.

- The October calendar window and **Stage L / 2026-Q4 remain OPEN** on October 26. Stage transitions are trigger-/quarter-governed; do not create a daily Stage M or falsely seal the month.
- Original Stage research is attributed to its actual producer (Web GPT); Independent GPT A1/A2 are subsequent custody/relation layers, not native Stage reruns or independent scientific reproduction.
- `Git path exists` / `blob SHA matches` / `PR merged` / `checks ran` / `research claim validated` are different evidence predicates. The two linked maintenance records explicitly do **not** claim tests or scientific benchmark replay.
- Before a same-date maintenance write, inspect fresh `main`, open PRs and the exact owner path. If another agent has already merged the owner, verify it and report `NO_CHANGE_REQUIRED` instead of creating duplicate PRs; if a draft overlaps, coordinate before writing.
- Preserve October 19 source/review claims and older Stage artifacts as dated history. Any newly proven contradiction requires a forward correction with a source and a logical timestamp, never a retroactive author or quarter rewrite.

**Scope of this README update:** current navigation and collision-safe recovery only; no code, template, source register, stage synthesis, or underlying research result is changed.

## December 27 MTD navigation / 十二月迄今研究导航

[December 2026 month-to-date research](stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) · [source register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register) · [evidence chart](stage-l-2026-q4/EVIDENCE_CHART.md#december-27-comparison) · [review](stage-l-2026-q4/RESEARCH_REVIEW.md#december-27-documentary-self-review). 2 stable successor versions, actual date and cutoff retained separately; Stage L and December remain OPEN. The existing November retrospective and October cross-year synthesis retain their exact historical evidence scopes.

## December 30 as-of annual research route / 年内迄今研究

[2026 YTD independent successor](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md) compares I–K and partial L at the retained Dec27 source cutoff; it preserves the October YTD and leaves 2026 OPEN. No annual close or Stage synthesis is asserted.

[December 31 repository practice bridge / native implementation history](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-12-30.md#repository-practice-2026-12-31) connects the retrospective A–L record with the June 19 repository inception, native implementation milestones and the separately tested December 31 candidate. The Dec27 external source cutoff and OPEN period remain unchanged.

## 2027 directory handoff / 2027 年目录承接

**Archive boundary / 历史归档边界:** [2026 year-end evidence snapshot](https://github.com/lostlight530/sci-render-kit/releases/tag/v2026.12-31-evidence-snapshot) is the fixed prior-year publication. Retain the A–L stage paths, source IDs, exact cutoff and evidence dispositions in the original records, including the [Stage L brief](stage-l-2026-q4/STAGE_BRIEF.md), [December reconstruction](stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) and [2026 YTD synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md). A new calendar year does not turn these records into FINAL research or establish a new Stage. The next native Stage owner and scope require the actual [native specification](FIRST_BATCH_SPECIFICATION.md) and eligible evidence, not an invented quarter folder

**Current routing / 新记录路径:** The established directories are already year-independent; retain them and use the actual logical date in new file identities

| Surface / 对象 | Existing canonical location / 现有规范路径 | 2027 rule / 承接规则 |
| --- | --- | --- |
| Independent A1/A2 | `maintenance/frontier-research/annotations/` | Use the existing `YYYY-MM-DD_A1_SOURCE_CONTENT_REVIEW.md`, month-start `YYYY-MM-DD_A1_MONTH_START_SOURCE_CONTENT.md`, and `YYYY-MM-DD_A2_MONTH_RELATIONS.md` forms only after corresponding work; reset the month-to-date evidence window without rewriting prior dates |
| D7/D10/D14/D30 | `maintenance/frontier-research/annotations/` | Keep distinct original audit identities, actual cutoffs and existing naming; no pre-created audit receipts |
| Native Stage/Part and longitudinal work | `maintenance/frontier-research/` and `longitudinal/` | Follow the native owner and eligible trigger; preserve A–L history and do not use a calendar handoff as a Stage synthesis |
| Historical corrections and audits | [historical-audits index](../../historical-audits/INDEX.md) | Preserve its numbered subject categories and add only actual dated corrections to their appropriate owner; no annual copy or move |

The December [A1](annotations/2026-12-31_A1_SOURCE_CONTENT_REVIEW.md), [A2](annotations/2026-12-31_A2_MONTH_RELATIONS.md) and [D30 AS_OF](annotations/2026-12-30_D30_PERIODIC_AS_OF.md) remain separate retained evidence. ISO W53 of 2026 spans the new-year boundary through 2027-01-03; this handoff neither splits that identity nor declares a weekly close

The January 1 [A1 month-start source carryover](annotations/2027-01-01_A1_MONTH_START_SOURCE_CONTENT.md) and [A2 relationship review](annotations/2027-01-01_A2_MONTH_RELATIONS.md) are now retained at their existing paths. They distinguish the empty January A1 primary window from the readback of December evidence; the A2 review follows the accepted A1. These records do not establish a new January native execution or a Stage synthesis

Read the [maintenance cadence](../../docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md), [independent operating bridge](../../docs/03-maintenance-and-audit/independent-gpt/README.md), [machine configuration](../cadence.yaml), and [date-aware scanner](../../core/maintenance_cadence.py) before actual maintenance. The scanner already determines calendar-month status using the supplied year and month; no year-specific code change or new schedule is necessary. This handoff records no execution or new figure recipe/source identity, rendering and recipient evidence

中文：保留 2026 归档与既有 A–L 阶段、来源身份、时间截点；2027 使用原有日期化目录与研究归属，实际任务发生且满足合同后才形成新文件。保留 2026-W53 跨年窗口；不提前生成 2027 日度、周度、月度或阶段产物，不将目录承接、软件发布或后续修正视为 图形配方与来源身份、渲染及接收证据 的新验证

## 2027-01-01 current closing routes

[Stage L partial documentary synthesis](stage-l-2026-q4/STAGE_SYNTHESIS.md) · [post-window register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md#2027-01-01-end-window-source-reconciliation) · [annual documentary assessment](longitudinal/LONGITUDINAL_SYNTHESIS_2026_2027-01-01.md). The former OPEN remarks above refer to their historical cutoffs. Calendar 2026 has closed; evidence remains bounded.

### Evidence expansions and corrections

The expansion files are source candidates, parallel-proposal reconciliation and dated reviewer ledger supplements, triggered by actual additional evidence, not a periodic task or automatic native admission. Preserve their original producer, event date and source coverage.

- [2026-10-19_ALTAIR_620_INTERACTION_SOURCE_CANDIDATE.md](annotations/expansion/2026-10-19_ALTAIR_620_INTERACTION_SOURCE_CANDIDATE.md)
- [2026-10-19_SECOND_PASS_RELEASE_EVIDENCE_CANDIDATES.md](annotations/expansion/2026-10-19_SECOND_PASS_RELEASE_EVIDENCE_CANDIDATES.md)
- [2026-10-19_STAGE_I_K_PLOTLY_WRAPPER_SOURCE_DELTA.md](annotations/expansion/2026-10-19_STAGE_I_K_PLOTLY_WRAPPER_SOURCE_DELTA.md)
- [stage-c-2024-q3_LEDGER.md](annotations/expansion/stage-c-2024-q3_LEDGER.md)
- [stage-e-2025-q1_LEDGER.md](annotations/expansion/stage-e-2025-q1_LEDGER.md)

Corrections record an actual factual, method or object-identity reconciliation; they are not routine daily research or historical overwrite.

- [2026-10-28_A1_A2_GIT_TREE_OBJECT_ID_ERRATUM.md](corrections/2026-10-28_A1_A2_GIT_TREE_OBJECT_ID_ERRATUM.md)
- [RECONCILIATION_2026-10-19_STAGE_I_TO_L.md](corrections/RECONCILIATION_2026-10-19_STAGE_I_TO_L.md)

## Directory entry points

[Independent annotations](annotations/README.md) · [additional source candidates](annotations/expansion/README.md) · [corrections](corrections/README.md) · [longitudinal synthesis](longitudinal/README.md). Each Stage directory has its own landing page explaining its subject, Parts and original review state. [Operational maintenance](../README.md) remains separate.
