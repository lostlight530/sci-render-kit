# Contributing

## Open research contributions

For independent research-method or positioning changes, start with [`OPEN_RESEARCH.md`](./OPEN_RESEARCH.md). For new bounded research records, use [`RESEARCH_TEMPLATE.md`](./RESEARCH_TEMPLATE.md). Implementation, MANIFEST, figure/communication contracts, maintenance, and historical evidence remain authoritative for their own surfaces.

Contributions should strengthen scientific-figure semantics, renderer correctness, communication integrity, accessibility, reproducibility, documentation, or public metadata without turning presentation success into scientific validation.

## Start from the owning surface

Keep a change with the layer that owns it:

- renderer/runtime implementation and tests;
- recipe schemas and machine-readable metadata;
- backend adapters and capability boundaries;
- quality, accessibility, publisher-target, uncertainty, and communication contracts;
- figure evidence and communication-transfer records;
- `MANIFEST.yaml` and active contracts;
- current explanatory documentation;
- repository infrastructure such as `.github/`, security, citation, CodeMeta, and release metadata.

Use `docs/03-maintenance-and-audit/DOCUMENT_STATUS.md` to distinguish current contracts from dated/historical records.

### 长期数据与图表版本关联 / Longitudinal source and figure version linkage

**中文**：提交配方、后端或图表 evidence sidecar 的修改，应保留输入数据 ID、源 commit、配方与渲染器版本、环境、出版目标、审查命令与实际结果，以及语义正确性尚未验证的部分；固定发行的版本 DOI 不自动标识当前 `main` 的图表；科研阶段展示必须明确 raw／derived 与冻结归档对象的区别

**English**: Recipe, backend or figure-evidence changes should retain input identity, source commit, recipe and renderer versions, environment, publisher target, actual check command/results and remaining semantic unknowns. A frozen version DOI does not identify figures built from current `main`; stage presentations distinguish raw inputs, derived graphics and archived software objects

## Scientific communication integrity

Keep these boundaries explicit:

```text
render success != scientific validity
claim binding != entailment
uncertainty metadata != statistical validation
publisher profile != acceptance
accessibility support != WCAG certification
backend source != runtime availability
communication transfer != inherited scientific authority
assertion basis != correctness
coverage ratio != probability
repository DOI != figure validity
```

Unknown metadata stays unknown. Do not invent provider/model versions, publisher acceptance, accessibility conformance, source authority, or review state.

Claim relations remain explicit declarations and must not be inferred from pixels, captions, filenames, legends, prose, or data values.

## Implementation and contract changes

For executable or machine-contract changes:

1. define or reproduce the behavior at a named revision;
2. add or update proportionate tests/fixtures;
3. update the owning schema/profile/quality/communication contract when semantics change;
4. synchronize `MANIFEST.yaml`, examples, and explanatory docs where required;
5. retain explicit non-inheritance constraints for communication transfer.

Backend source presence is not evidence that a backend runtime is installed or semantically equivalent to another backend.

### 阶段图表与研究证据验收 / Stage figures and research evidence review

图形输出必须能追溯到具体源、配方、执行环境、确定的运行输出和人工解释；区别所用配色／辅助标识、渲染正确性、统计误差表达与科研结论；不能把自动生成 PNG、SVG、SARIF 或发行 DOI 当成科学验证；检查未运行就记录 NOT_EXECUTED，历史阶段数据按原日期保留

Figure output must trace to source, recipe, environment, concrete run artifact and human interpretation. Distinguish visual styling and auxiliary cues, rendering correctness, uncertainty semantics and scientific conclusions. PNG/SVG/SARIF generation or release DOI is not scientific validation. Record unrun checks as NOT_EXECUTED and preserve historical stage cutoffs

## Verification

Run tests, rendering checks, schema/profile validation, accessibility checks, or external tools relevant to the changed surface and supported by the environment. Record exact commands and observed results.

Do not report an unrun backend, publisher validator, accessibility audit, or renderer check as passed. Engineering validation of a rendered artifact is not scientific validation of the underlying claim.

## Documentation and historical evidence

Prefer the smallest current owning document. Do not rewrite historical snapshots merely because terminology or current behavior changed. Correct current interpretation forward while retaining earlier point-in-time evidence.

## Publication and citation metadata

`CITATION.cff`, `codemeta.json`, and `RELEASE_POLICY.md` describe the public software publication. A DOI identifies an archived software object; it does not prove scientific validity, publisher acceptance, accessibility conformance, backend availability, or R3 reproduction.

## Pull requests

Use the repository pull-request template and include:

- the problem and bounded change;
- affected renderer/schema/profile/contract/example/documentation/metadata surfaces;
- scientific-communication implications;
- verification actually performed;
- relevant backends/tools/checks not exercised;
- compatibility and historical impact;
- security/privacy impact;
- a practical rollback.

## Security, privacy, license, and attribution

Follow `SECURITY.md` for sensitive reports. Do not publish credentials, private data, or exploit details requiring coordinated disclosure.

Contributions to repository-owned work are licensed under the repository license. Third-party material retains its original attribution and licensing, and Git/PR history remains the source of contribution attribution.

## Repository infrastructure

See the [GitHub contribution and automation index](.github/INDEX.md) for the local template, workflow and maintenance boundaries. The repository-root README remains the public project entry point.
