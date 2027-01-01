# Document Status — sci-render-kit

**Status:** active document-governance router  
**Calibrated:** 2026-10-04  
**Stage note:** the August 2026 scientific-communication phase closed on 2026-08-31

This file classifies current repository surfaces by role and authority. It is a router, not an independent source of renderer behavior, backend availability, publisher acceptance, accessibility conformance, communication validity, or scientific truth.

See `docs/README.md` for the repository documentation taxonomy.

## Class 01 — implementation and explanation

Primary implementation and explanatory surfaces:

```text
sci_render.py
core/
backends/
tests/
scripts/
requirements-python313.txt
Makefile
package.json
README.md
docs/01-source-and-explanation/ARCHITECTURE.md
```

Implementation determines actual renderer, audit, transfer, and sidecar behavior. README and Architecture explain current behavior and must remain bounded by implementation and active contracts.

`core/maintenance_cadence.py` is executable source. Source presence is not scanner execution.

## Class 02 — machine configuration, communication contracts, examples, and scholarly metadata

Current capability and communication constraints include:

```text
MANIFEST.yaml
OPEN_RESEARCH.md
RESEARCH_TEMPLATE.md
metadata/
profiles/
quality/
recipes/
docs/02-examples-and-contracts/RESEARCH_CONTRACT.md
docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md
docs/02-examples-and-contracts/FIGURE_CLAIM_CONTRACT.md
docs/02-examples-and-contracts/COMMUNICATION_TRANSFER_CONTRACT.md
docs/02-examples-and-contracts/ASSERTION_BASIS_AND_COMMUNICATION_COVERAGE.md
examples/
AGENTS.md
CONTRIBUTING.md
CITATION.cff
codemeta.json
RELEASE_POLICY.md
LICENSE
```

`OPEN_RESEARCH.md` is the durable repository-level open-research method and positioning guide. `RESEARCH_TEMPLATE.md` is prospective scaffolding for bounded research records. Both remain subordinate to current implementation, `MANIFEST.yaml`, machine configuration, and more specific figure/communication contracts; neither replaces the native `maintenance/frontier-research/` specification/templates nor rewrites historical Stage/Part records.

Machine-readable presence does not establish scientific validity, publisher acceptance, WCAG certification, backend runtime availability, statistical validity, or entailment.

`CITATION.cff`, `codemeta.json`, and `RELEASE_POLICY.md` describe public software discovery, citation, release, and archival identity.

```text
repository DOI != figure validity
citation metadata != publisher acceptance
publication identity != backend availability
DOI != R3 reproduction
```

## Class 03 — current maintenance and repository governance

Current maintenance surfaces include:

```text
docs/03-maintenance-and-audit/DOCUMENT_STATUS.md
docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md
docs/03-maintenance-and-audit/README.md
docs/03-maintenance-and-audit/independent-gpt/README.md
maintenance/cadence.yaml
.github/pull_request_template.md
.github/ISSUE_TEMPLATE/
```

These files govern maintenance, recovery, contribution, and delivery behavior. They do not outrank implementation, machine configuration, or subject-specific communication contracts for renderer/scientific semantics.

## Class 04 — active frontier-research documentation

The current longitudinal frontier-research documentation surface is:

```text
maintenance/frontier-research/
```

`maintenance/frontier-research/FIRST_BATCH_SPECIFICATION.md` is the active documentation-method authority for this surface. Its templates and instantiated stages govern research framing, source/object discrimination, evidence charting, synthesis, review, correction/reconciliation, longitudinal routing, handoff, and contributor responsibility within the frontier-research documentation family.

This surface is explicitly non-normative to repository runtime and capability state. It does not outrank current implementation, `MANIFEST.yaml`, machine-readable configuration, or active subject-specific research contracts.

```text
frontier-research documentation method != runtime capability
structured research artifact != scientific truth
research handoff != authority transfer
later template revision != earlier stage rewrite
```

Instantiated Stage and Part records remain bounded by their declared evidence window and executed method. Later corrections move interpretation forward without silently rewriting earlier research artifacts.

## Historical and dated evidence

Dated maintenance records and materials under `history/` remain point-in-time evidence. The August stage, frontier material, FOUR/FIVE/SIX_DAY consolidations, correction records, demonstrations, and later dated reconciliations remain recoverable at their original time boundary.

```text
historical snapshot != current contract
current path presence != earlier execution
later success != earlier success
correction != history rewrite
```

A later current document can narrow or correct interpretation without pretending that the corrected meaning existed at the earlier observation time.

## Current authority by question

### Renderer / communication question

```text
current implementation
> current schema/profile/configuration/machine contract for the subject
> active subject-specific contract
> revision-matched executable/operational evidence
> current explanatory documentation
> current maintenance/document router
> historical records
```

### Publication or citation question

```text
CITATION.cff / codemeta.json / RELEASE_POLICY.md / DOI record
```

These identify the software publication and citation surface; they do not validate a figure, source claim, uncertainty method, accessibility conformance, or publisher acceptance.

### Maintenance/document-routing question

Use the current maintenance contract, this router, cadence configuration, and current repository state. Dated maintenance records inform history but remain time-scoped.

## Scientific communication hard boundaries

```text
render success != scientific validity
claim binding != entailment
claim relation = explicit declaration only
uncertainty metadata != statistical validation
publisher profile/alignment != acceptance
accessibility support/metadata != WCAG certification
backend source != runtime availability
communication transfer != inherited authority
assertion basis != correctness
coverage != quality
coverage ratio != probability
```

## Execution evidence boundary

```text
implementation presence != execution evidence
scanner source != scanner execution
checker definition != checker execution
contract inspection != checker PASS
historical render/test PASS != current PASS
```

Unknown or unexecuted evidence remains unknown or unexecuted. A documentation, metadata, or profile update must not manufacture render/runtime evidence.

## Current stage interpretation

The 2026-08-24 through 2026-08-31 scientific-communication phase is closed. Later maintenance and publication updates do not reopen that historical phase.

Current September state must be recovered from current repository truth and current dated records rather than copied from an August or earlier September snapshot.


## Nightly September reconciliation — 2026-09-22

Current-main review covers September maintenance through 2026-09-22, including the merged Stage C 2024-Q3 frontier reconstruction and the active figure/communication evidence contracts.

Current interpretation:
- the August scientific-communication stage remains closed;
- September remains month-to-date;
- Stage C reconstruction is research documentation and does not establish renderer/backend runtime success, publisher acceptance, WCAG conformance, statistical validity, entailment, or independent reproduction;
- current implementation and machine contracts remain authoritative for capability claims;
- no render/test/scanner execution is claimed by documentary maintenance alone.

No standalone maintenance/audit sidecar is created by this nightly pass.


## 2026-09-23 dual-view annotation on the 2026-09-22 router

### View 1 — N-1 / 2026-09-22 router state

The router remains the point-in-time communication/document authority map for that cut.

### View 2 — N / 2026-09-23 current interpretation

Stage D / 2024-Q4 is later current repository state. Its presence updates current communication-research routing but does not become retroactive 2026-09-22 evidence.

```text
N_MINUS_1_ROUTER_STATE
+
N_CURRENT_ROUTER_INTERPRETATION
!= EARLIER_AVAILABILITY_REWRITE
!= SCIENTIFIC_VALIDITY
```
## 2026-09-24 A1 full-period reconciliation

Cutoff: 2026-09-23.

Re-read the complete September Stage A→D communication-research sequence together with evidence/source records, reconstructions, reviews, syntheses, handoffs, current manifest/router and longitudinal owners.

```text
RENDER_SUCCESS
!= SCIENTIFIC_VALIDITY
CLAIM_BINDING
!= ENTAILMENT
ACCESSIBILITY_SUPPORT
!= CERTIFICATION
PUBLISHER_PROFILE
!= ACCEPTANCE
CHECKSUM
!= REPRODUCTION
```

No external audit file is created. Historical stage communication evidence remains point-in-time evidence.
## Stage E current document-routing reconciliation — 2026-09-24

Current frontier-research documentation now includes `stage-e-2025-q1/` and `longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q1.md`.

The earlier same-day A2 observation that no Stage E path existed remains valid at that earlier cut. Later research delivery advances current routing only.

~~~text
STAGE_E_RESEARCH_PRESENT
!= RENDER_VALIDITY
!= SCIENTIFIC_VALIDITY
!= ACCESSIBILITY_CERTIFICATION
!= PUBLISHER_ACCEPTANCE
!= INDEPENDENT_REPRODUCTION
~~~
## Stage F current document-routing reconciliation — 2026-09-25

Current frontier-research documentation now includes `stage-f-2025-q2/` and `longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q2.md`.

Stage E remains preserved point-in-time research. Stage F advances current research routing only.

~~~text
STAGE_F_RESEARCH_PRESENT
!= RENDER_VALIDITY
!= SCIENTIFIC_VALIDITY
!= ACCESSIBILITY_CERTIFICATION
!= PUBLISHER_ACCEPTANCE
!= INDEPENDENT_REPRODUCTION
~~~


## Stage G current document-routing reconciliation — 2026-09-26

Current frontier-research documentation now includes `stage-g-2025-q3/` and `longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q3.md`.

Stage A→F communication research remains preserved point-in-time documentation. Stage G advances current research routing only.

```text
STAGE_G_RESEARCH_PRESENT
!= LOCAL_RENDER_EXECUTION
!= RENDER_VALIDITY
!= SCIENTIFIC_VALIDITY
!= ACCESSIBILITY_CERTIFICATION
!= PUBLISHER_ACCEPTANCE
!= INDEPENDENT_REPRODUCTION
```


## Stage H current document-routing reconciliation — 2026-09-28

Current `main` contains `maintenance/frontier-research/stage-h-2025-q4/`, and `maintenance/frontier-research/LONGITUDINAL_INDEX.md` already records the Stage H / 2025-Q4 relation in the current documentary lineage.

The current `maintenance/frontier-research/longitudinal/` directory still ends at `LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q3.md`. This reconciliation therefore does **not** infer, manufacture, or claim an A→H longitudinal synthesis artifact that is not present.

Stage H remains `NON_NORMATIVE / SEARCH_BOUNDED` frontier-research documentation. This correction repairs current routing metadata only; it does not change implementation, machine-contract semantics, active research/communication contracts, release authority, reproduction status, or scientific validity.

```text
render success != scientific validity
uncertainty metadata != statistical validation
accessibility support != WCAG certification
maintenance clean != scientific validation
Stage H presence != runtime capability
LONGITUDINAL_INDEX relation != synthesis artifact presence
historical stage record != current runtime authority
```


## September natural-month close — 2026-09-30

On the natural final calendar day of September, current temporal state is `calendar-month-close`. Earlier `month-to-date` statements remain point-in-time observations for their declared cutoffs and are not rewritten retroactively.

This is a temporal/current-state reconciliation only. It does not change implementation semantics, capability calibration, active subject-specific contracts, closed August stage status, frontier-research authority, reproduction status, or scientific validity.

```text
render success != scientific validity
uncertainty metadata != statistical validation
accessibility support != WCAG certification
maintenance clean != scientific validation
calendar-month close != reproduction
calendar-month close != runtime validation
historical month-to-date observation != current month-close state
```

The current machine-readable temporal owner is `MANIFEST.yaml`; `calibrated: "2026-09-22"` remains unchanged because maintenance freshness alone is not a capability/profile/architecture recalibration trigger.

## October month-open reconciliation — 2026-10-01

On 2026-10-01 (Asia/Shanghai), September's natural calendar-month close remains point-in-time evidence while the current October calendar state returns to `month-to-date`.

This repair changes current temporal routing only. It does not change renderer/backend implementation, recipe or communication contracts, publisher/accessibility semantics, closed August-stage status, frontier-research authority, reproduction status, or scientific validity.

```text
current implementation > machine contracts > current maintenance/authority records > historical snapshots
render success != scientific validity
uncertainty metadata != statistical validation
accessibility support != WCAG certification
maintenance clean != scientific validation
month-to-date != runtime validation
historical month-close evidence != current calendar state
```

The machine-readable temporal owner is `MANIFEST.yaml`. The dated reconciliation record is `maintenance/OCTOBER_OPEN_RECONCILIATION_2026_10_01.md`.


## Special historical-narrative closeout — 2026-10-04

Current authority review confirms that Stage H / 2025-Q4 is already part of the active frontier-research documentary lineage. The longitudinal index identity header is synchronized to A→H.

The separate additive longitudinal synthesis artifact remains bounded to A→G / 2025-Q3. Stage H presence does not authorize inference of an A→H synthesis.

```text
LONGITUDINAL_INDEX_A_TO_H
!= LONGITUDINAL_SYNTHESIS_A_TO_H

STAGE_H_DOCUMENTATION
!= RUNTIME_CAPABILITY
!= SCIENTIFIC_VALIDATION
!= INDEPENDENT_REPRODUCTION
```

Historical `FRONTIER_ALIGNMENT.md`, the August stage-maintenance index and earlier consolidation snapshots remain point-in-time historical documents and are not rewritten.

The machine-readable `MANIFEST.yaml` temporal `as_of` is intentionally not advanced solely for this narrative closeout because its declared meaning is last explicit calendar-state reconciliation, not a maintenance heartbeat.

No Stage I, runtime result, scientific-validation result or reproduction result is created.

## October–November maintenance reconciliation — 2026-11-30 (as-of)

Observation: 2026-11-30T00:05:44.894Z (UTC), logical date 2026-11-30 Asia/Shanghai; inspected main `c3577a6c76e889aa47283b352cb70ca7dcc01091`. This is an explicit current calendar-state reconciliation, not a daily heartbeat or a replay of historical maintenance.

- The date-only classifier in `core/maintenance_cadence.py` labels 2026-10-31 and 2026-11-30 `calendar-month-close`, and 2026-11-01 / 2026-12-01 `month-to-date`. The current temporal fields in MANIFEST are aligned to the November 30 date label. The August stage-close fields and capability calibration are preserved.
- October calendar window has elapsed; October historical execution completeness is UNKNOWN where original receipts are unavailable. November natural-month FINAL remains NOT_DUE at this morning observation (before 2026-12-01T00:00:00+08:00). A last-day calendar label is not a completed monthly audit or full-day execution receipt.
- Daily: closed-PR metadata from the October–November window includes [#163](https://github.com/lostlight530/sci-render-kit/pull/163), [#279](https://github.com/lostlight530/sci-render-kit/pull/279), [#283](https://github.com/lostlight530/sci-render-kit/pull/283). These are delivery evidence, not a per-day execution ledger. Missing original external runner receipts are EXECUTION_NOT_OBSERVED, not a reconstructed PASS or FAILED. Retain [October 23 Daily drift](../../maintenance/2026-10-23-daily-drift-reconciliation.md) with its original scope and evidence.
- Weekly: all 28 configured canonical paths were present in the pinned nontruncated tree; this is path inventory, not full semantic validation. The 11 dated first-level maintenance documents in this window were retrieved and their scope/identity screened. D7/D10/D14 and the November 28 operational audit retain their original independent audit roles and cutoffs, and are not counted as native Weekly or Monthly execution.
- Monthly: retain [October month-open](../../maintenance/OCTOBER_OPEN_RECONCILIATION_2026_10_01.md) and [temporal semantics reconciliation](../../maintenance/TEMPORAL_AS_OF_SEMANTICS_RECONCILIATION_2026_10_04.md) as original observations. The current calendar state is reconciled here rather than rewriting those dated records. October final execution and November full-month execution are not established by this inventory.
- Verification: GitHub state, canonical path inventory, dated-record identity screening and current source/contract reading executed; seven cases executed once against the shared transcribed date classifier in Python 3.13.5 (exit 0), not three native checker runs. Full checkout blocked by DNS in the execution environment; native checker, suite, CLI, renderer/runtime and scientific reproduction NOT_EXECUTED. Overall PARTIAL_VERIFIED.

No new historical Daily, Weekly or Monthly records, A1/A2 output, Stage research, scientific result or merge receipt is implied by this correction. Render success is not scientific validity; accessibility support is not WCAG certification.

## December 31 bounded maintenance reconciliation — 2026 close preparation

Observation: 2026-12-31T06:37:43Z UTC (14:37:43 Asia/Shanghai), inspected main [`ef13cd0ab70e763d2ea8b4d0e929c77c23893ae6`](https://github.com/lostlight530/sci-render-kit/commit/ef13cd0ab70e763d2ea8b4d0e929c77c23893ae6), complete tree `83755f27ab230e34d0c915d99f01a366dc372293`, 485 tracked blobs; no open PR at baseline. This explicit calendar snapshot reconciles the December last-day label in `MANIFEST.yaml`; capability calibration and the closed August phase remain unchanged.

- The actual local Daily, Weekly and Monthly scanner runs used Python 3.13.5 and caller date 2026-12-31 in an isolated checkout. Each returned `calendar-month-close` and the configured historical August phase `closed`, with 0 errors, 0 warnings and 2 informational findings (negative-control/historical evidence where applicable, advisory capability-calibration age). Weekly and Monthly each produced 28 configured baseline hashes and four historical inventory entries. These are structural as-of checks, not proof of a completed day, week, natural month or scientific reproduction.
- The [D30 independent audit](../../maintenance/frontier-research/annotations/2026-12-30_D30_PERIODIC_AS_OF.md) retains its actual earlier cutoff. All 60 registered A1/A2 path/blob identities through Dec30 matched the inspected tree. December now has 31 distinct dated pairs / 62 retained A records; the two Dec31 paths matched the actual merged-file identities in [A1 #407](https://github.com/lostlight530/sci-render-kit/pull/407) and [A2 #408](https://github.com/lostlight530/sci-render-kit/pull/408). This is a custody/relation check, not a fresh reconstruction of the original 60 executions. The D7/D10/D14/D20/D28/D30 identities and historical scopes remain unchanged.
- [Stage L December MTD research](../../maintenance/frontier-research/stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) and the [Dec30 annual YTD synthesis](../../maintenance/frontier-research/longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md) retain their selected-source cutoff 2026-12-27T03:01:25.529Z. The Dec31 maintenance observation does not extend the external acquisition window or create a new research Part, Stage synthesis, handoff, publication or annual final. Render success, source identity, mark semantics, accessibility and recipient acceptance remain separate
- W53 extends across year-end, and the December/2026 natural window does not elapse until 2027-01-01T00:00:00+08:00; no final closure before the actual end, and no historical Daily/Weekly/Monthly execution inferred from a date label. Original predecessor records remain intact.

中文：本次按实际本地扫描与固定 Git 证据完成 12 月 31 日收尾前维护和现行日历快照对账，保留独立 A1/A2、D 系列、原生三种维护及 Stage 研究的不同证据身份；W53、12 月、2026 年和 Stage L 尚不作最终结算，不改变源代码、科研来源、发行记录和历史截止时间

## 2027-01-01 calendar-state readback

The local read-only weekly structural scanner was run with caller date 2027-01-01 in the isolated checkout (Python 3.12.16). It returned month-to-date for the January calendar and closed for the distinct configured August 2026 stage, 0 errors / 0 warnings / 2 informational findings, 28 configured baseline hashes and four retained history entries. These establish scanner semantics, not completion of January, an ISO week or a research experiment. The prior Dec31 state is retained above at its observation cutoff. [Stage L post-window documentary review](../../maintenance/frontier-research/stage-l-2026-q4/RESEARCH_REVIEW.md#2027-01-01-post-window-documentary-review) is a separate research record.
