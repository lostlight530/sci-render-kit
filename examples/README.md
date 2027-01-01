# Examples

These examples show current repository entry points
They are not GitHub workflow instructions and do not imply scientific validation

See [Document Status](../docs/03-maintenance-and-audit/DOCUMENT_STATUS.md) for current-versus-historical document authority

## Baseline render

```bash
python3 sci_render.py examples/line_chart.yaml --profile nature --backend matplotlib
```

For the 10pt accessible-line-chart demo, use the presentation target for a positive audit/render; using the Nature target deliberately fails its 7pt maximum. A declared special float such as `.nan`, `.inf` or `-.inf` returns P1 `nonfinite-number` before dispatch; do not replace it with null unless that was the intended data meaning.

A successful unified render may produce

```text
<figure>
<figure>.manifest.json
<figure>.prov.json        # Matplotlib path
<figure>.a11y.json        # when accessibility is declared
<figure>.evidence.json
```

Project evidence identifiers are stable semantic names
File existence does not imply scientific validity

## Claim communication example

```yaml
research_context:
  artifact_id: experiment-42
  evidence_envelope_ref: evidence/run-42.evidence.json
  claim_audit_ref: claim-audits/run-42.claim-audit.json
  claim_refs: [claim_42]
  claim_bindings:
    - visual_ref: series:treated
      claim_refs: [claim_42]
      relation: supports
      evidence_ref: evidence/run-42.evidence.json

process_disclosure:
  ai_assistance: used
  ai_tools: [declared-tool-id]
  human_review: partial
```

```text
binding != entailment
evidence ref != evidence sufficiency
human review != peer review
```

## Assertion basis in figure evidence

A bounded evidence excerpt can look like

```json
{
  "figure": {
    "file_sha256": "sha256:...",
    "identity_basis": "runtime-observed-local-bytes"
  },
  "claim_communication": {
    "assertion_basis": "recipe-declared",
    "inferred_bindings": false
  },
  "process_disclosure": {
    "basis": "recipe-declared",
    "automatic_ai_detection_used": false
  }
}
```

```text
recipe-declared = where the relation came from
recipe-declared != scientifically verified
```

## Communication coverage example

`communication_audit.coverage` may contain

```json
{
  "counts": {
    "figure_claim_count": 2,
    "valid_binding_count": 2,
    "indexed_claims_with_binding_count": 2,
    "supports_binding_count": 1,
    "supports_with_evidence_context_count": 1
  },
  "ratios": {
    "indexed_claim_binding_ratio": 1.0,
    "supports_evidence_context_ratio": 1.0
  },
  "aggregate_score": null
}
```

Interpretation

```text
indexed_claim_binding_ratio=1.0
  = every figure-level indexed claim has at least one valid binding

supports_evidence_context_ratio=1.0
  = every declared supports binding has some declared evidence/audit/provenance context

neither ratio = truth / entailment / evidence sufficiency / probability
```

## Communication transfer example

After a figure-evidence sidecar exists

```bash
python core/communication_transfer.py \
  output/figure.evidence.json \
  --destination manuscript-main-text \
  --purpose publication-handoff \
  --output output/figure.communication-transfer.json
```

The transfer preserves bounded communication context and explicit non-inheritance constraints

```text
communication transfer != entailment
upstream reference != inherited scientific validity
publisher destination != acceptance
human review != peer review
```

The machine companion contract is `metadata/communication_transfer.contract.yaml`

## Accessibility example

```yaml
accessibility:
  require_alt_text: true
  alt_text: "Line chart comparing the declared series over six observations."
  redundant_encoding: required
```

WCAG-related checks are scoped design support, not whole-document conformance certification

## Uncertainty example

```yaml
uncertainty:
  kind: confidence-interval
  level: 0.95
  semantics: "95% interval from the declared upstream analysis"
  source_ref: analysis.json
```

The renderer preserves this declaration but does not validate the upstream statistical method

## Optional backends

```bash
python3 sci_render.py examples/line_chart.yaml --profile presentation --backend ggplot2
python3 sci_render.py examples/line_chart.yaml --profile presentation --backend observable
```

Adapter source presence does not prove optional R/Node runtime availability
Observable HTML retains a declared external Plot dependency unless separately vendored

## Daily / weekly / monthly maintenance examples

The local scanner can be invoked at each maintenance horizon

```bash
python core/maintenance_cadence.py daily --as-of 2026-08-31
python core/maintenance_cadence.py weekly --as-of 2026-08-31
python core/maintenance_cadence.py monthly --as-of 2026-08-31
```

Interpretation

```text
daily
  local current-surface drift
  no canonical hash baseline
  no history inventory

weekly
  current-document / machine-contract reconciliation
  canonical SHA-256 baseline
  history snapshot inventory

monthly
  calendar-month / phase-close baseline
  canonical SHA-256 baseline
  history snapshot inventory
  explicit period_status
```

On 2026-08-31 the configured August stage should report

```text
calendar_month: calendar-month-close
stage: closed
```

These scanner results are maintenance evidence only

```text
maintenance clean != scientific validity
weekly hash baseline != semantic equivalence
calendar-month close != reproduction
```

The dated first complete three-cadence demonstration is recorded under `maintenance/` and is a reference example, not a normative contract

## Local maintenance boundary

Local checks are optional maintenance aids, not GitHub merge gates, scientific validation, WCAG certification or publisher acceptance

## Current native Tool CLI and offline Evidence Console

Synthetic example recipe: `examples/line_chart.yaml` (local demonstration only, not scientific data). Use `python3 tool_cli.py invoke figure_audit --args-file examples/tool_request.json --format json --output output/figure-audit.json` to obtain an actual pre-render audit receipt. Use `python3 tool_cli.py plan --plan-file examples/tool_plan.json --output output/plan-preview.json` for a no-execution approval preview; `--approve` is required to execute the bounded plan. Open `ui/tri_repo_console.html` locally and import either JSON to inspect status and original metadata. The viewer never invokes the renderer or an agent, and optional Observable backend support is not proven by the presence of `examples/line_chart_observable.yaml`.

## Example lifecycle

This folder owns current inspectable usage examples and synthetic fixtures. Update an example when a supported input/output or documented invocation changes, and verify it with the applicable test or actual local run. A generated output or user-provided data is separate from the checked-in example and its presence is not a successful execution receipt.
