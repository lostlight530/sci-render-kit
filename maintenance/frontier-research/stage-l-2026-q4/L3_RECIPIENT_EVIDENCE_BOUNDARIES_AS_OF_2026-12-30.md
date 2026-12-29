# Frontier Research Part L3 — Recipient evidence boundaries / 接收方证据边界

## 0. Part identity

- **Repository:** `lostlight530/sci-render-kit`
- **Specification version:** `2026-09-19-first-batch`
- **Stage:** `L / 2026-Q4`
- **Part ID:** `L3`
- **Title:** Locating a figure's failure between input, encoded geometry, delivery and recipient interpretation
- **Research design:** `TARGETED_EVIDENCE_SYNTHESIS + COMPARATIVE_TECHNICAL_STUDY`
- **Research window:** `2026-10-01` through the retained selected-source cutoff `2026-12-27T03:01:25.529Z`
- **Research performed/reconstructed on:** `2026-12-30` Asia/Shanghai (documentary reread)
- **Source cutoff:** retained observation cutoff as above; present direct reread on Dec30 does not extend selected-event coverage
- **Coverage achieved:** `SOURCE_BOUNDED`; actual Stage scope pinned to main `628994f36f6b5d1e2f553003a0451e74997063b6`
- **Status:** `IN_PROGRESS / DOCUMENTARY_PREPARATION` as a proposed Part; Stage L remains `IN_PROGRESS / QUARTER_OPEN`; not a quarter synthesis or closure

## 1. Research question and rationale

> Which evidence identifies the locus of a figure-communication failure, and which observation cannot substitute for another when input, visualization recipe and displayed outcome diverge?

L1 and L2 each explain a separate release mechanism; the December brief adds parser and mark-mapping cases. L3 compares conditions across these heterogeneous mechanisms rather than re-counting their releases. A receiver who can load a file may still see incorrect representations, while successful browser rendering cannot establish source-data semantics. This distinct comparison uses a common diagnostic dimension, not a shared evaluation population.

## 2. Scope and unit of analysis

The analytic unit is a **failure locus with a source-backed mechanism and discriminating observable**, associated with a release already retained in the research records. The release remains its own object. Its related code change, test fixture, note and wrapper dependency do not become independent replicates. November's two release records and charter remain contextual; this Part does not add them to the formal Stage register or reclassify older Parts.

## 3. Eligibility and selection criteria

### Include

- Existing October L1/L2 and December register objects, with their own source cutoffs and release identities
- November monthly context where the published observation addresses distribution, interpretation or accessible representation
- Repeated source-family links only for the distinct mechanism they support

### Exclude

- New source events beyond retained cutoff; current reread does not expand the event list
- Candidate-only sources in earlier parallel reconciliation; any unapproved Stage admission
- Downstream adoption, marketing, benchmark comparison or claims unsupported by a shared empirical design

### Hold / unresolved

Actual recipient-renderer environment, independent reproduction, valid scientific inference, measured accessibility outcome and final Stage review.

## 4. Discovery/search method actually executed

| ID | Surface | Exact query/navigation | Executed at | Filters/limits | Coverage limitation |
|---|---|---|---|---|---|
| Q-L3-1 | Repository fixed tree | `/git/trees/<main-tree>?recursive=1` followed by pinned Stage L brief, Parts, Oct/Nov/Dec monthly owners, register, chart and review | Dec30 Shanghai | Tree not truncated; fixed main above | Documentary source hierarchy, not runtime |
| Q-L3-2 | Six registered Stage objects and two November contextual release objects | GitHub REST `/repos/{owner}/{repo}/releases/tags/{tag}`, exact rows in section 6 | Dec30 Shanghai | Known-source reread only, 8/8 resolved and marked stable | Not a release-list resurvey; no date-window expansion |
| Q-L3-3 | W3C documentary context | [SVG Working Group charter](https://www.w3.org/2026/11/svgwg-charter.html), official page text and deliverables | Dec30 Shanghai | Existing November citation | Charter and draft status, not formal certification |

The December 27 documentary predecessor read selected source diffs and tag ancestry as documented in the register. This Part relies on those documentary receipts and does not represent their execution as its own.

## 5. Research-object and source selection

| Existing object/context | Source | Decision | Reason |
|---|---|---|---|
| O13, O14 | S13, S14 | INCLUDE existing | Resize context and compiler alignment as separate controlled mechanisms |
| November monthly objects and charter | N-context (monthly reconstruction) | INCLUDE as context only | Loadability, visible semantics and access constraints; no new Stage object admission |
| O-LD01, O-LD02 | S-LD01/a, S-LD02/a | INCLUDE existing | Input type fidelity and missing-value mapping are distinct acceptance loci |
| O-D27-01, O-D27-02 | S-D27-01/... and S-D27-02/... | INCLUDE existing | Units, label/placement behavior and wrapper dependence |
| Other releases | None | HOLD | No event resurvey undertaken |

## 6. Source authority and provenance

Release IDs and publication timestamps were re-read, matching the retained date/order. Each project is authoritative for its published release description, not for a local execution. Origin is not independent confirmation of another project's claim.

| Released object · record ID | Publication UTC | Source family | Existing evidence role |
|---|---|---|---|
| [plotly/plotly.js@v4.1.2](https://github.com/plotly/plotly.js/releases/tag/v4.1.2) · 403709561 | 2026-10-05T12:51:28Z | plotly/plotly.js | Original Part object |
| [vega/vega-lite@v6.5.0](https://github.com/vega/vega-lite/releases/tag/v6.5.0) · 406922864 | 2026-10-08T14:27:59Z | vega/vega-lite | Original Part object |
| [observablehq/plot@v0.6.19](https://github.com/observablehq/plot/releases/tag/v0.6.19) · 435830716 | 2026-11-05T22:27:53Z | observablehq/plot | November retrospective context |
| [plotly/plotly.js@v4.3.1](https://github.com/plotly/plotly.js/releases/tag/v4.3.1) · 461175185 | 2026-11-28T00:09:39Z | plotly/plotly.js | November retrospective context |
| [vega/altair@v6.4.0](https://github.com/vega/altair/releases/tag/v6.4.0) · 472362225 | 2026-12-07T13:55:40Z | vega/altair | December registered selection |
| [antvis/G2@v5.4.9](https://github.com/antvis/G2/releases/tag/v5.4.9) · 464816139 | 2026-12-01T13:29:46Z | antvis/G2 | December registered selection |
| [plotly/plotly.js@v4.4.0](https://github.com/plotly/plotly.js/releases/tag/v4.4.0) · 493326379 | 2026-12-22T18:25:33Z | plotly/plotly.js | December registered selection |
| [plotly/plotly.py@v7.3.0](https://github.com/plotly/plotly.py/releases/tag/v7.3.0) · 495192397 | 2026-12-23T20:31:01Z | plotly/plotly.py | December registered selection |

The November W3C charter start date is 2026-11-05 and its mapped-accessibility deliverable is stated as Working Draft. It describes governance and intended testing, not a finished new accessibility standard. Exact tag commits and constituent PR identities for December remain in the [source-object register](SOURCE_OBJECT_REGISTER.md); this Part did not independently re-fetch all constituent patches.

## 7. Evidence extraction / charting

| Finding candidate | Object / source owner | Source observation | Evidence class | Independent validation |
|---|---|---|---|---|
| F-L3A | O13/O14; L1/L2 | ResizeObserver, center alignment correction | Published release record | NOT_EXECUTED |
| F-L3B | November context | Package exports/null-scale type and hover/range/Sankey changes; charter mapping work | Publisher record / standards-governance context | NOT_EXECUTED |
| F-L3C | O-LD01/02; December supplement | JSON nested data handling and missing-value geometry, retained upstream source fixtures | Same-origin release and source context | NOT_EXECUTED |
| F-L3D | O-D27-01/02 | Date error-unit support, link-label fallback and automatic placement; package configuration pins renderer | Release and retained source/ancestry evidence | NOT_EXECUTED |

No independent contrary experimental source was selected during this known-source reread. Section 9 uses mechanistic counterexamples and alternative explanations, not invented counter-execution results.

## 8. Observations

### O1 — Loading and displaying are different outcomes

Observable Plot v0.6.19 records package exports and null-scale transform typing changes; Plotly.js v4.1.2 separately records resize changes. The first concerns resolution/typing, the second display context. Neither release establishes a recipient's loaded bytes or observed result. See [November reconstruction](MONTH_2026_11_RECONSTRUCTION.md) and [L1](L1_PLOTLYJS_V412.md).

### O2 — Authored data and mapped marks are different outcomes

The December brief ties Altair v6.4.0 to structured JSON handling and G2 v5.4.9 to a null interval case. Prior source extraction identifies the loader and mark placement as distinct loci. These are publisher-reported/revision-bounded mechanisms; a checked-in fixture is not a new run by this Part.

### O3 — An encoded relation and what the recipient reads are different outcomes

December's Plotly.js v4.4.0 publication supports date-axis error bars, labels on Sankey links and auto-placement for supported trace labels. Prior retained source analysis differentiates duration from absolute time, empty-template fallback from suppression and label geometry from source relation. Plotly.py v7.3.0 declares the JS transition to 4.4.0. One dependency relation is not two independent rendering confirmations.

### O4 — Visual presence and accessible comparison are different outcomes

The W3C charter explicitly concerns accessibility mappings and testing; it is not a new verified recipient result. A visible label, exposed name or description, and successful reader comparison remain distinct outcomes.

## 9. Counterevidence and competing interpretations

A source-bound selection can make evidence requirements appear to develop in a coherent order because it intentionally selects examples with separable layers. No adoption or industry-progress metric was measured. The direct release reread also finds that Vega-Lite v6.5.0 mentions ResizeObserver-based sizing alongside its scoped image alignment fix: two release features can concern similar host behavior, but this does not establish a shared test, implementation or cross-project causality. A browser's successful gallery run could preserve the path while losing an unused nested value. A figure can preserve every input token yet display a null mark as a misleading quantity. Unchanged image bytes cannot prove the renderer version or accessible representation is identical.

## 10. Negative space

No scoped common dataset, pinned local browser execution, rendered image comparison, actual loader assertion output, recipient accessibility-tree test, human reading study, independent confirmation or field coverage resurvey. No assertion that missing evidence does not exist elsewhere.

## 11. Critical appraisal

Descriptive authority appraisal: distinguish exact publisher release metadata, retained project-source context and standards governance. Strength: six registered Stage release records plus two contextual stable release records and dated documentary claims could be recovered. Limitation: same-origin descriptions do not certify behavior, and prior Plotly.py constituent coverage was first 100/179 files. Consequence: retain separate local questions and exclude correctness score, adoption and statistical generalization.

## 12. Analysis

A scientific visualization's interpretability depends on a chain of **non-substitutable observables**. Diagnostic order does not impose a universal architecture; it identifies the smallest state one must inspect when a purported equality or success claim fails.

| Locus | Candidate controlled comparison (not executed) | Observable acceptance | False positive excluded |
|---|---|---|---|
| Resolved distribution | Same package identifier, compare actual entry point/bundle vs cached alternative | Exact loaded byte identity and resolved version | Manifest matches but wrong library loaded |
| Typed input | Nested arrays/objects vs scalar strings; null vs zero | Typed parse assertion before compiler | Browser opens despite unused data mutation |
| Encoding / mark / unit | Date duration vs percent; absent value vs valid negative | Mark presence/position and declared units against fixed data | Appealing visible mark with incorrect interval |
| Renderer / layout | Fixed recipe under different viewport/font, then fixed geometry with different label rank | Correct mark-label/leader association and expected visible relation | Data hash retained while displayed comparison changes |
| Handoff / accessible reading | Same represented values with or without usable text/accessible name | Intended comparison available in the chosen representation | File accessible by URL but meaning inaccessible |

Use a valid positive control alongside each negative case. Otherwise, suppressing all marks or all labels could produce a misleading pass in a missingness-only test. Separate input preservation, visual interpretation and recipient evidence before evaluating scientific claim support.

这项比较以故障发生层为分析单位，不把多个发行版本折成一个性能序列；先确认实际加载的字节及类型，再核对单位、缺测和标记映射，再判断布局是否保留预期关联，最后检查接收方能否获得同一比较所需信息；每项均需要独立观察，反例设计只是后续复验条件，不是新运行结果

## 13. Interpretation and competing explanations

Source facts describe bounded implementation changes; the proposed five-locus analysis is a derived interpretive model. It does not require all figure systems to share one pipeline. A different renderer might solve the same communication problem through a different representation, or a source author might select another comparison. Neither case contradicts the requirement to name the observed state. Claim entailment and uncertainty calibration remain separate scientific questions.

## 14. Relation to this repository

`CONTEXTUAL / WATCH`: source-backed comparison sharpens figure-evidence review, claim-binding scope, date-unit uncertainty expression, recipe/backend provenance and accessibility intent. Publisher profile, delivery identity and actual recipient representation should remain separate. The selected releases do not establish use of a particular upstream renderer here, an influence relation, or an obligation to change runtime.

## 15. Current-repository implication boundary

- Current implementation defect established? UNKNOWN / NOT_AUDITED
- Current active-contract drift established? UNKNOWN / NOT_AUDITED
- Current documentation drift established? UNKNOWN / NOT_AUDITED
- Candidate follow-up: separate revision-bound acceptance of one fixed recipe, typed input, date-unit/mark expectations, viewport context and equivalent accessible representation
- Runtime change justified by this Part alone? NO

## 16. Method amendments / deviations

| Date | Change | Reason | Effect |
|---|---|---|---|
| 2026-12-30 | Add a comparative Part over retained selected-source records | Distinguish several failure loci before considering Stage synthesis | Uses existing event cutoff, no new release admissions, not pre-registered |

## 17. Contribution and instrument provenance

Owner-directed documentary comparison, exact repository-source and eight release-record reread by assistant using GitHub connector; W3C charter read as official public page. Research analysis and document self-review performed by this contributor. See [contributor record](CONTRIBUTOR_STATEMENT.md). Upstream software and source material remain their authors' work; review independence not established.

## 18. Part conclusion

`SUPPORTED_OBSERVATION / BOUNDED_COMPARATIVE_INTERPRETATION / NO_RUNTIME_CHANGE / NO_CONTRACT_CHANGE`

The retained release evidence is sufficient to specify materially different checks for the intended scientific comparison: loading, typed data preservation, mark/unit semantics, display layout and recipient interpretation. None is validated simply because another succeeded. This is a source-bounded analytic contribution, not proof of cross-backend output parity, uncertainty calibration, independent reproduction, scientific correctness or accessible use.

## 19. Unresolved questions

- What actual receiver runtime and bundle are used in a controlled comparison?
- How will a domain-appropriate scientific reference distinguish valid uncertainty from visually plausible intervals?
- Which recipient representation and user task should be compared, and by which independent verifier?

## 20. Inputs to Stage synthesis

A later Stage synthesis may carry forward the distinctions above with original L1/L2 and monthly source identities, the actual source cutoff and the absence of reproduction. Current Stage L and December remain open; no canonical STAGE_SYNTHESIS, final handoff or `FRONTIER_STAGE_COMPLETE` is authorized by this Part.
