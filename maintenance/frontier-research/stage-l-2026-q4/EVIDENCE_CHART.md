# Evidence and comparison chart — Stage L / 2026-Q4

## Variables and authority
Variables: object/release, date, published change, claimed capability/behavior, analytic evidence consequence, provenance/source family, independent verification state, negative space. Method: descriptive authority appraisal + chronological comparison, no quantitative meta-analysis.

| Finding | Object | Publisher-described evidence | Research interpretation | Authority/directness | Independent reproduction | Temporal scope |
|---|---|---|---|---|---|---|
| F-L1 | O13 | Plotly.js 4.1.2 changes responsive resizing to ResizeObserver instead of window resize events and documents image-export config in schema. | Viewport and host resize events are observable parts of interactive-figure reproducibility; host layout can modify what a recipient sees. | S13: direct release assertion; one origin | `UNKNOWN / NO_LOCAL_RUN` | 2026-10-05 |
| F-L2 | O14 | Vega-Lite 6.5.0 fixes image-mark center alignment when a secondary channel is undefined. | Compiler revision changes spatial interpretation of a declarative spec even without changed data. | S14: direct release assertion; one origin | `UNKNOWN / NO_LOCAL_RUN` | 2026-10-08 |

## Comparison across research objects
The selected objects share a **provenance boundary** but not a common experimental population, success metric or runtime. Changes between releases cannot be counted as continuous improvement. Different publishers are independent origins for their own releases, not independent corroboration of one release's correctness.

## Competing interpretation and negative-space chart
- Strong alternative: object selection exposes the provenance dimensions this study prioritizes; it is not representative sampling of the whole field.
- Unsupported: release announcements => independent conformity; public documentation => successful local reproduction; same vendor sources => independent confirmation.
- Missing: measured downstream adoption, release-by-release controlled output comparison, independent specialist review, `sci-render-kit` runtime/contract audit.
- Schema/format/SDK changes can be incompatible or source-specific; no forced equivalence judgment.

## December 10 extraction / 12 月 10 日证据对照

[December supplement](STAGE_BRIEF.md) adds the variables `failure locus`, `control shape`, and `observable acceptance` for the December comparison. October rows are not recoded. Charting is descriptive and same-producer; no combined scores or execution measurements

| Finding · object | Observable source fact | Locus and control | Not established |
|---|---|---|---|
| F-L3 · O-LD01 | S-LD01 announces gallery replay; S-LD01a changes nested JSON schema and conversion handling | Loader: preserve array/object identity distinct from scalar strings | Browser replay performed, chart encoding parity, independent reproduction |
| F-L4 · O-LD02 | S-LD02 lists null fix; S-LD02a includes mark mapping, grouped null/negative fixture and SVG snapshot | Geometry: distinguish missing, zero and genuinely negative inputs | Universal null handling, output equality, no downstream effect |

The paths are complementary failure loci, not equivalent experiments: browser availability could improve while input fidelity remains unchanged, and correct structured types do not guarantee correct mark placement. Source IDs resolve in the [additive register](SOURCE_OBJECT_REGISTER.md); publisher fixture presence is not a new local result

## December 27 comparison

| Object | Compared boundary | Source-supported contrast and/or negative control | Validation |
| --- | --- | --- | --- |
| O-D27-01 | Date-axis duration, link label semantics and automatic positioning | Percent/sqrt excluded for date axes; fallback is not silent suppression; viewport/rank changes representation. | Source inspection only; no executed acceptance |
| O-D27-02 | Versioned wrapper-to-renderer dependency | Fixed package configuration binds 4.4.0; does not establish actual loaded bundle or independent evidence. | Source inspection only; no executed acceptance |

Cross-check [specific conditions and longitudinal interpretation](MONTH_2026_12_RECONSTRUCTION.md), [fixed source identities](SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register). No aggregate research-quality score, quantitative performance claim or independent reproduction. Earlier rows are retained as originally scoped.

## 2027-01-01 end-window comparison

| Object | Inspected predicate | Counterexample or uncertainty | Evidence boundary |
| --- | --- | --- | --- |
| O-D31-01 / S-D31-01a | Shared datum encodings allow scale, legend and conditions | Two field definitions on a single shared color channel are expected to be rejected | Publisher test code and source diff, no observed test execution |
| O-D31-01 / S-D31-01b | Non-unit layered projection preserves default projection type | Single, multiple and nested layer specs may otherwise produce different defaults | Explicit compiler patch and tests, no local renderer/output receipt |

This compares a validation predicate with a compiler default, not two independent releases or a new measured rendering result.
