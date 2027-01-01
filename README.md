# sci-render-kit

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22791375.svg)](https://doi.org/10.5281/zenodo.22791375) · [Open Research](OPEN_RESEARCH.md) · [Research Template](RESEARCH_TEMPLATE.md)

> Declarative scientific-figure compilation with explicit uncertainty semantics, accessibility intent, publisher-target boundaries, claim-to-visual communication, assertion basis, dimensional communication coverage, runtime audit, portable figure evidence, bounded communication transfer, and phase-aware maintenance

## Reading routes / 阅读入口

- **Use and integration:** [Examples](examples/README.md) · [Architecture](docs/01-source-and-explanation/ARCHITECTURE.md) · [Interoperability Verification](docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md)
- **Research contracts:** [Research Contract](docs/02-examples-and-contracts/RESEARCH_CONTRACT.md) · [Figure Claim Contract](docs/02-examples-and-contracts/FIGURE_CLAIM_CONTRACT.md) · [Communication Transfer](docs/02-examples-and-contracts/COMMUNICATION_TRANSFER_CONTRACT.md) · [Assertion Basis & Communication Coverage](docs/02-examples-and-contracts/ASSERTION_BASIS_AND_COMMUNICATION_COVERAGE.md)
- **Current maintenance:** [Maintenance](docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md) · [Document Status](docs/03-maintenance-and-audit/DOCUMENT_STATUS.md) · [Documentation Taxonomy](docs/README.md)
- **Research history:** [Research and Maintenance History Index](historical-audits/RESEARCH_MAINTENANCE_HISTORY_INDEX.md) · [Longitudinal Research](maintenance/frontier-research/README.md) · [August Stage Close](docs/03-maintenance-and-audit/history/STAGE_2026_08_MAINTENANCE.md) · [Frontier Alignment](docs/03-maintenance-and-audit/history/FRONTIER_ALIGNMENT.md)

## Positioning

`sci-render-kit` does not decide whether a scientific conclusion is correct. It compiles a declarative recipe into a supported visual artifact while keeping communication semantics inspectable and portable

![Recipe-data preview and evidence map: control 1.0, 1.8, 2.4, 3.0; treatment 1.0, 2.2, 3.5, 4.9; P0 schema, P1 audit, backend render, P2/P3 checks, manifest, figure evidence, optional transfer](docs/01-source-and-explanation/recipe-and-evidence-map.svg)

The static SVG projects the four observations from [accessible-line-chart.yaml](recipes/accessible-line-chart.yaml) using solid-circle and dashed-triangle cues. It is a documentation drawing, not a canonical renderer artifact or an accessibility-conformance result. [Renderer](sci_render.py) · [Figure evidence](core/figure_evidence.py) · [Communication transfer](core/communication_transfer.py) · [Offline evidence console](ui/tri_repo_console.html) (local JSON receipt viewer)

本图依据可访问性示例 recipe 的原始数值绘制，control = 1.0, 1.8, 2.4, 3.0；treatment = 1.0, 2.2, 3.5, 4.9；以线型与标记形成冗余视觉线索，并列展示 P0—P3、证据与可选传播交接路径；这不是后端真实渲染回执，也不声称通过 WCAG 或出版验收

```text
recipe
  ↓ P0 schema
visual/accessibility runtime checks
  ↓ P1 communication audit
claim/process communication audit
  ├─ assertion basis
  └─ dimensional communication coverage
  ↓ backend capability resolution
backend render
  ↓
P2 artifact-integrity checks
  ↓
P3 publisher-target checks
  ↓
render manifest + provenance/accessibility sidecars
  ↓
figure-evidence
  ↓ optional bounded handoff
communication-transfer
  ├─ claim bindings / upstream context
  ├─ uncertainty/process/audit context
  └─ explicit non-inheritance constraints
```

Repository maintenance is a separate read-only plane over this communication stack

```text
daily -> local drift
weekly -> full current communication/document reconciliation
monthly / phase-close -> canonical baseline + history inventory
```

The repository separates renderability, runtime visual/accessibility predicates, declared communication coverage, transfer context, and scientific validity. P1 rejects non-finite numeric recipe/profile values before backend dispatch; the transfer rejects non-finite source JSON before copying context. [Interoperability verification](docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md) explains the finite-number boundary

## Stable internal identifiers

```text
sci-render-kit/runtime-quality
sci-render-kit/render-manifest
sci-render-kit/provenance
sci-render-kit/a11y
sci-render-kit/figure-claim-binding
sci-render-kit/figure-claim-audit
sci-render-kit/process-disclosure
sci-render-kit/figure-evidence
sci-render-kit/communication-transfer
sci-render-kit/maintenance-cadence
sci-render-kit/maintenance-report
```

Project identifiers are unversioned

Real external/runtime versions remain evidence when genuinely known, including WCAG 2.2 references, CFF 1.2.0, Matplotlib/NumPy/Python/ggplot2/R versions, and pinned Observable Plot 0.6.17

## Tool / CLI / Agent integration (2026-10-19)

The additional [offline three-repository Evidence Console](ui/tri_repo_console.html) consumes selected JSON files for local, read-only comparison. It accepts this repository's native `sci-render-kit/tool-adapter` envelopes (including approval previews and completed agent plan steps) plus explicitly named legacy receipt profiles. See the [UI contract](docs/02-examples-and-contracts/TOOL_UI_STYLE.md). This file-import viewer is distinct from `tool_cli.py --format html` (a static single-run report). Neither surface checks current GitHub status, executes code, nor establishes WCAG/scientific validity.

To view a result, create a JSON receipt with `python3 tool_cli.py list --output output/tools.json` or `python3 tool_cli.py plan --plan-file examples/tool_plan.json --output output/plan-preview.json`, then open the console HTML file locally and select that JSON. Actual execution requires explicit `--approve` on the CLI; the browser never approves or runs tools.


`agent_tools.py` exposes allowlisted, nonrendering `figure_audit` and `communication_transfer` tools. `tool_cli.py` presents structured JSON, consistent terminal status and an offline HTML report. Actual scientific figures still use the repository-owned `sci_render.py` pipeline.

```bash
python3 tool_cli.py list
python3 tool_cli.py invoke figure_audit --args '{"recipe":"recipes/accessible-line-chart.yaml","profile":"presentation"}' --format text
python3 tool_cli.py list --format html --output output/tool-catalog.html
python3 -m unittest tests.test_tool_cli -v
```

The accessible demo declares 10pt text: presentation audit exits 0 (observed), while Nature target audit exits 1 (font-size error, target max 7pt). See the [Tool / CLI / Agent and UI contract](docs/02-examples-and-contracts/TOOL_CLI_AGENT.md). Pre-render project checks do not assert publisher acceptance, actual rendering, WCAG conformance, independent reruns or truth.

## Capability map

| Surface | Status | Boundary |
|---|---|---|
| `metadata/recipe.schema.yaml` | Implemented current machine contract | recipe structure; schema success != scientific validity |
| `metadata/communication_transfer.contract.yaml` | Implemented current machine contract | bounded transfer shape; not publisher/scientific validation |
| `sci_render.py` | Implemented | unified schema/rule/backend/evidence path |
| `core/accessibility.py` | Implemented | text alternatives; up to 32 default non-color style signatures for distinct series; not guaranteed perceptual separation or WCAG certification |
| `core/color_encoding.py`, `core/palettes.py`, `core/cvd_simulation.py` | Implemented | project safeguards, not universal perceptual guarantees |
| `core/uncertainty_legend.py` | Implemented | explicit uncertainty terminology; not statistical-validity inference |
| `core/claim_binding_audit.py` | Implemented | claim/process consistency + communication coverage; no pixel/entailment inference |
| `core/figure_evidence.py` | Implemented | portable identity/upstream/basis/audit evidence index |
| `core/communication_transfer.py` | Implemented | bounded downstream communication handoff + non-inheritance constraints |
| `core/maintenance_cadence.py` | Implemented maintenance scanner | read-only local structural maintenance evidence |
| Matplotlib backend | Implemented | PNG/SVG/PDF + manifest/provenance evidence |
| ggplot2 backend | Environment-dependent implementation | PNG/SVG/PDF where runtime exists |
| Observable backend | Implemented | HTML; pinned view-time network dependency unless vendored |
| experimental modules | Experimental | not canonical scientific-communication capability |

## Recipe research context

```yaml
research_context:
  artifact_id: result-figure
  evidence_envelope_ref: ../epistemic/evidence/run.evidence.json
  claim_audit_ref: ../epistemic/claim-audits/run.claim-audit.json
  provenance_ref: ../epistemic/provenance/run.prov.json
  data_artifact_ref: ./data/result.csv
  claim_refs: [claim_1, claim_2]
  claim_bindings:
    - visual_ref: panel:A
      claim_refs: [claim_1]
      relation: illustrates
    - visual_ref: series:treatment
      claim_refs: [claim_2]
      relation: supports
      evidence_ref: ../epistemic/claim-audits/run.claim-audit.json
```

Allowed declared relation labels

```text
supports
illustrates
contextualizes
compares
derived-from
```

```text
visual binding != verified entailment
supports label != evidence sufficiency
claim reference != claim truth
```

Bindings are never inferred from titles, legends, colors, data values, or pixels

## Figure Claim Audit

`core/claim_binding_audit.py` emits findings under `sci-render-kit/figure-claim-audit`

It checks malformed/duplicate bindings, claim-index mismatch, `supports` relations lacking declared evidence context, process-disclosure inconsistency, unresolved local-looking references, and visual-ref multiplicity

It does not inspect pixels, query literature, verify citations, determine entailment, or judge scientific truth

## Assertion basis

Figure-side evidence records how values entered the record

```text
figure bytes            -> runtime-observed-local-bytes
recipe/profile identity -> runtime-observed local bytes + canonical serialization
claim refs/bindings      -> recipe-declared
process disclosure       -> recipe-declared
uncertainty semantics    -> recipe-declared
upstream refs            -> recipe-declared-with-optional-local-resolution
local ref resolution     -> runtime-observed-local-filesystem
```

```text
assertion basis != correctness
recipe-declared supports != verified support
```

The process path records `automatic_ai_detection_used: false`

The renderer does not infer AI authorship/use from captions, prose, pixels, or metadata

## Dimensional communication coverage

`claim_communication_coverage(recipe)` reports separate dimensions including

```text
figure_claim_count
valid_binding_count
distinct_visual_ref_count
distinct_bound_claim_count
indexed_claims_with_binding_count
bindings_with_evidence_ref_count
bindings_with_any_evidence_context_count
supports_binding_count
supports_with_evidence_context_count
process_disclosure_declared_field_count
```

Derived ratios

```text
indexed_claim_binding_ratio
binding_evidence_context_ratio
supports_evidence_context_ratio
```

Example

```text
supports_evidence_context_ratio = 1.0
```

means every declared `supports` binding has some declared evidence/audit/provenance context

It does not mean the support relation is correct, evidence is sufficient, the figure proves the claim, or truth probability is 1.0

```json
{"aggregate_score": null}
```

No composite communication-quality score is manufactured

## Two runtime evidence planes

```text
runtime_validation
  profile: sci-render-kit/runtime-quality

communication_audit
  profile: sci-render-kit/figure-claim-audit
  coverage: {...}
```

Visual/accessibility/artifact/publisher predicates stay separate from claim/process/reference communication audit

## Figure Evidence

After successful canonical rendering, `core/figure_evidence.py` writes `<figure>.evidence.json` under `sci-render-kit/figure-evidence`

It can index figure/recipe/profile identity, backend/sidecars, upstream evidence/audit/provenance/data refs, claim bindings, assertion basis, communication coverage, process disclosure, uncertainty semantics, runtime validation, and R1 replay-addressable status

Scientific validity is never inherited from upstream references

## Communication Transfer

`core/communication_transfer.py` creates a bounded downstream view over an existing `sci-render-kit/figure-evidence` sidecar

The source JSON must carry the expected figure-evidence profile; wrong-profile input fails explicitly

The transfer can preserve

```text
claim refs / bindings
upstream evidence / claim-audit / provenance context
uncertainty semantics
process disclosure
communication audit
runtime validation
```

Destination and purpose are caller-declared when supplied and are not inferred from pixels, captions, filenames, or prose

Required non-inheritance constraints include

```text
scientific_validity_inherited: false
entailment_inherited: false
evidence_sufficiency_inherited: false
statistical_validity_inherited: false
peer_review_inherited: false
publisher_acceptance_inherited: false
accessibility_conformance_inherited: false
```

```text
communication transfer != entailment
upstream reference != inherited validity
publisher target != acceptance
accessibility metadata != WCAG certification
```

## Process disclosure

```yaml
process_disclosure:
  ai_assistance: used
  ai_tools: [declared-provider-or-tool]
  human_review: partial
  disclosure_ref: methods.md
```

The evidence record identifies this as `recipe-declared` and records `automatic_ai_detection_used: false`

```text
AI disclosure != AI detection
AI disclosure != authorship adjudication
human review != peer review
provider/tool label != output validity
```

## Uncertainty semantics

A displayed uncertainty object should declare its kind/semantics

```yaml
uncertainty:
  kind: confidence-interval
  level: 0.95
  semantics: "95% interval produced by the declared analysis method"
  source_ref: analysis.json
```

Bounds alone do not establish a confidence interval, credible interval, or valid uncertainty model

The renderer preserves declared semantics; it does not validate upstream statistics

## Accessibility semantics

WCAG 2.2 is used with scoped semantics

- SC 1.1.1 — text-alternative support
- SC 1.4.1 — do not use color as the sole required information channel
- SC 1.4.3 — text contrast support where applicable
- SC 1.4.11 — required graphical objects/boundaries need sufficient contrast against adjacent colors

`adjacency_check=true` is a stricter project all-pairs palette safeguard, not a universal WCAG requirement

CVD simulation is an extra robustness check, not WCAG certification

### Multi-series non-color cues (2026-10-19)

When `accessibility.redundant_encoding: required` is set for supported series chart types, `core/accessibility.py` retains the existing first eight generated marker/line/hatch signatures. The default generator combines additional Matplotlib-compatible polygon markers, line-style patterns and hatch densities to produce **32 distinct backend-effective cue signatures** for up to 32 distinct series labels. The validator checks `marker + line_style` for lines, `marker` for scatter and `hatch` for bars, instead of counting style fields the backend does not draw. It normalizes absent marker/line-style aliases (such as `none`, `None`, or empty strings), and rejects a scatter series without a visible marker or a line series with neither a marker nor a drawn line when `redundant_encoding=required`. Plain unhatched bars may still be a distinct baseline alongside hatched bars. At 33 or more default-generated series, signatures can repeat; `sci_render.evaluate_pre_render_rules` continues to emit an error-severity `non-color-cue` finding when effective signatures collide. Callers can declare `accessibility.series_styles` overrides when distinct cues are needed beyond the default budget.

This is a **structural signature count**, not demonstrated visual separability, a screen-reader evaluation, color-vision suitability, backend feature parity or a WCAG conformance result. The configured rule severity determines whether a finding blocks rendering. Run `python3 -m unittest tests.test_accessibility -v` and a pinned Matplotlib fixture before a real-world rendering claim.

## Publisher-target profiles

Publisher presets are machine-readable project configuration targets

```text
profile alignment != publisher certification
profile alignment != acceptance
profile alignment != complete submission compliance
```

The repository is not an official Nature/Science/Cell/IEEE validator

## Backends and real runtime versions

The Matplotlib subprocess uses the invoking `sys.executable`, so it stays in the caller's selected Python environment rather than resolving a separate `python3` from PATH. This does not install Matplotlib or guarantee a backend is available. Windows callers capturing CLI output should decode UTF-8 explicitly.

Matplotlib 后端沿用调用者解释器，不再依赖 PATH 中另一个 `python3`，环境依赖和实际渲染结果仍需分别核验

Internal profile IDs are unversioned, but factual runtime versions remain evidence

- Matplotlib provenance records Matplotlib, NumPy, and Python versions
- ggplot2 manifest records installed ggplot2 and R versions
- Observable defaults to a pinned `@observablehq/plot` 0.6.17 CDN ESM import at view time; `--offline-assets` optionally copies caller-supplied D3 and Plot UMD bytes beside HTML, recording local SHA-256 without asserting upstream version authenticity or browser conformance

### 研究阶段、出版与可视化证据身份 / Research stage, publication and visual-evidence identity

**中文**：本仓是科学图形生成与证据交流工具，不是科学正确性认证服务；复现应固定数据集／配方／源修订、渲染后端和实际版本、输出产物、evidence sidecar 与执行环境；独立的 Daily／Weekly／Monthly 阶段研究不得根据图形已生成就推断研究完成；当前 `main` 会持续演进，已发行 GitHub tag 与 Zenodo version DOI 冻结各自软件版本；concept DOI `10.5281/zenodo.22791375` 只标识软件家族，不是现时源代码或任一图像生成运行的证明

**English**: This project compiles scientific figures and traceable communication evidence; it does not certify scientific correctness. Reproduction pins dataset, recipe, source revision, renderer backend and actual version, output artifacts, evidence sidecars and execution environment. Daily/Weekly/Monthly research stages are not completed merely because a figure was rendered. Live `main` evolves, while released tags and Zenodo version DOIs identify frozen software versions. Concept DOI `10.5281/zenodo.22791375` identifies the software family, not current source bytes or a particular rendering run

### Stage display and provenance contract / 长期阶段数据与图形证据

**中文**：Recipe、输入数据集、renderer/backend 版本、figure artifact、uncertainty/a11y 辅助数据、Figure Evidence、communication audit 和人工研究结论是不同对象；长期阶段展示必须保留源输入修订、recipe 与后端身份、生成时间、实际检查、缺口与失败，以及图像旁可回溯的证据；导出成功、界面可视化或 WCAG 风格检查不自动证明图形科研正确性及无障碍合规

**English**: Recipes, input datasets, renderer/backend versions, figure artifacts, uncertainty/accessibility sidecars, Figure Evidence, communication audits and human scientific conclusions are distinct objects. Longitudinal views should retain source/input revision, recipe/backend identity, generation time, actually executed checks, gaps/failures and traceable evidence for every figure. Rendering success, visualization and a style check do not certify scientific correctness or WCAG conformance

## Reproducibility

- **R0 Traceable** — artifact/source identity located
- **R1 Replay-addressable** — recipe/data/profile/backend identities locate intended replay
- **R2 Environment-bounded** — relevant execution environment/dependencies captured
- **R3 Reproduced** — separate rerun + declared comparison

Sidecars/hashes/transfers/maintenance baselines do not self-award R3

## Daily / weekly / monthly maintenance

Maintenance is defined in [MAINTENANCE_CADENCE.md](docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md)

Current document authority is defined in [DOCUMENT_STATUS.md](docs/03-maintenance-and-audit/DOCUMENT_STATUS.md)

The closed August baseline is [STAGE_2026_08_MAINTENANCE.md](docs/03-maintenance-and-audit/history/STAGE_2026_08_MAINTENANCE.md)

```bash
python3 core/maintenance_cadence.py daily
python3 core/maintenance_cadence.py weekly
python3 core/maintenance_cadence.py monthly --as-of 2026-08-31
```

Current closed stage

```text
window: 2026-08-24 -> 2026-08-31
calendar_month: calendar-month-close
stage: closed
```

The scanner is read-only and does not render figures, inspect pixels, run tests, validate statistics, certify WCAG, predict publisher acceptance, call GitHub, or establish scientific validity

Historical `docs/03-maintenance-and-audit/history/FOUR_DAY_CONSOLIDATION.md`, `FIVE_DAY_CONSOLIDATION.md`, and `SIX_DAY_CONSOLIDATION.md` remain historical snapshots rather than current contracts

## Stage-close research calibration

The 2026-08-24 → 2026-08-31 architecture is informed by work on

- re-openable autonomous-science provenance
- transparent AI use/human oversight
- artifact-centered claim-aware observability
- trajectory-to-evidence qualification
- evidence-bounded claims/review
- end-to-end scientific-agent consistency
- claim-level auditability distinguishing coverage from soundness
- Praxist-style solution/evidence lineage
- ReproAgent-style persistent contracts
- long-horizon research phase behavior and regime-aware re-validation
- ScienceFlow-style persistent research segments/recovery
- process-level evaluation beyond final scores
- living research-software maintenance and metadata

Borrowed: portable claim/artifact relations, assertion provenance, dimensional communication coverage, explicit transfer constraints, and phase-aware maintenance

Not claimed: entailment verification, evidence sufficiency, provenance soundness, automatic AI detection, scientific validity, WCAG certification, publisher acceptance, or independent reproduction

See [FRONTIER_ALIGNMENT.md](docs/03-maintenance-and-audit/history/FRONTIER_ALIGNMENT.md)

## Cross-repository handoff

```text
auto-doc-engine/artifact-record
auto-doc-engine/artifact-lineage
        ↓
epistemic-pipeline/claim-verification
epistemic-pipeline/claim-transfer
epistemic-pipeline/evidence-envelope
        ↓
sci-render-kit/figure-claim-audit
sci-render-kit/figure-evidence
sci-render-kit/communication-transfer
```

No direct Python imports are required and no scientific validity is inherited through reference/transfer

## Scientific-integrity boundaries

```text
Render success != scientific validity
Assertion basis != correctness
Communication coverage != entailment
Coverage ratio != probability
Visual binding != verified entailment
Supports label != evidence sufficiency
Communication transfer != entailment
Uncertainty label != statistical validity
Accessibility support != whole-publication WCAG certification
Publisher alignment != acceptance
Provenance != truth
Human review != peer review
Maintenance clean != scientific validity
Calendar-month close != reproduction
Metadata != reproduction
```

## Governance boundary

GitHub Actions, CI, CodeQL, dependency bots, branch protection, and merge gates remain outside this research architecture

Local/manual checks are optional maintenance aids; test execution is not the completion criterion for this stage-close reconciliation

## Archived checkpoint — 2026-10-14

[v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/sci-render-kit/releases/tag/v2026.10-fourteen-day-evidence-checkpoint) is archived as [10.5281/zenodo.23365525](https://doi.org/10.5281/zenodo.23365525). For the software-family concept DOI, earlier versions and exact-checkpoint citation, see [Release and Archival Policy](RELEASE_POLICY.md).

## Global interoperability verification

The optional Python 3.13 distribution snapshot is recorded in `requirements-python313.txt`; run `python scripts/check_python_environment.py` for a revision-specific JSON version check, and `make test` for current local test contracts. Neither the version snapshot nor test source is a result from an unobserved execution

See [Interoperability Verification](docs/02-examples-and-contracts/INTEROPERABILITY_VERIFICATION.md) for current producer/consumer fixture semantics, CodeMeta 4 migration, external standards and explicit scientific/reproducibility boundaries
