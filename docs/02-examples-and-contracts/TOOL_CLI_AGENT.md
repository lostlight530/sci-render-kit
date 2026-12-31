# Scientific figure Tool / CLI / Agent console

## Dependency failure contract / 依赖不可用

`execute_tool_call` preserves its JSON envelope when a rendering/audit dependency cannot be imported: `status=error`, `result=null`, `error.code=DEPENDENCY_UNAVAILABLE`. This does not produce a substitute figure, award accessibility/scientific success, or install a backend.

审计或渲染依赖缺失时保留结构化错误，不输出伪造图件，也不自动安装后端

## 中文专业正文对照 / Chinese technical counterpart

**具体研究对象 / Concrete subject:** CLI 的受限工具列表、参数与可视化输出不会自动建立可远程授权的 Agent/MCP 服务

**English owning title:** Scientific figure Tool / CLI / Agent console

**图像证据判别 / Figure evidence reading:** 应分别取得源数据版本、recipe/profile、实际后端输出、manifest、声明绑定、上游 sidecar 与可访问性实测结果，不能将图像 bytes、示例文档或测试定义视为实际同行评审 / Keep source, recipe, backend, manifest and claim identities separate, verify the exact execution evidence before asserting quality or reproducibility

| English original section / 英文原章 | 中文对应定位 / Chinese section meaning |
| --- | --- |
| Where this sits | 本地 CLI 与真实渲染的职责边界 |
| Registered tools | figure_audit 与 communication_transfer 两项注册工具 |
| CLI: immediate practical use | recipe/profile、图件侧车与参数文件调用 |
| Programmatic Agent binding (no vendor SDK needed) | tool_definitions、execute_tool_call 接口 |
| Agent plan harness: human collaboration and bounded execution | 1–16 步计划的预检、批准与失败保留 |
| Stable result contract | status、check_status、退出码和报告路径 |
| UI style and accessibility scope | 目录、审批、静态报告与图件质量的区别 |
| Test and operational verification | 本地回归与独立验收的区别 |
| Offline tri-repository Evidence Console (optional) | 离线导入 JSON 回执，不执行工具或审批 |

**限界 / Limits:** 原有配置、图形行为与未知执行状态保持不变，本节不新增科学审定、出版接纳、WCAG 认证或真实浏览器通过声明 / Original behaviors and unknown states are unchanged, no scientific or publisher certification is implied


> Current implementation surface · 2026-10-19 · `sci-render-kit/tool-adapter`

## Where this sits

```text
caller / human / independent agent
    ├─ import agent_tools.tool_definitions() → JSON Schema declarations
    ├─ import agent_tools.execute_tool_call(name, arguments)
    └─ tool_cli.py (JSON / styled terminal / offline HTML)
                    ↓
          explicit allowlist dispatch
                    ↓
             existing core modules
                    ↓
        typed result + explicit error/domain finding
```

This is an **opt-in, local, synchronous** tool adapter. The caller orchestrates model decisions, approvals and persistence. No background agent, scheduler, online gateway, MCP server, remote model SDK, external provider authentication, unrestricted shell or automatic repository edits are introduced.

## Registered tools

`figure_audit` loads a local recipe and installed publisher preset, enforces the current JSON Schema, runs P1 visual and claim-communication findings, and explicitly does *not* render. `communication_transfer` delegates to `core.communication_transfer.build_communication_transfer` from an existing figure-evidence sidecar; it makes no acceptance or reproduction claim.

Tool names, required arguments and JSON Schema are inspected with `list` and `describe`. The registry rejects unknown tool names, unexpected argument keys, wrong value types and malformed JSON before calling implementation. Runtime paths are caller-supplied and are *not* sandboxed; execute only with appropriate filesystem permissions and inspect untrusted inputs independently.

## CLI: immediate practical use

From this repository root with its existing Python dependencies installed:

```bash
python3 tool_cli.py list --format text
python3 tool_cli.py describe figure_audit
python3 tool_cli.py invoke figure_audit --args '{"recipe":"recipes/accessible-line-chart.yaml","profile":"presentation"}' --format text
python3 tool_cli.py invoke communication_transfer --args '{"figure_evidence":"output/accessible-line-chart.evidence.json","destination":"local review","purpose":"handoff"}'
```

The accessible demo has explicit 10pt text. Invoking it with `profile=nature` returns domain `check_status=failed` and CLI exit 1 with the existing 7pt maximum; `presentation` returns `observed` and exit 0. An evaluation of `nonfinite-number` is likewise a P1 domain failure, not a rendering operation.

**JSON-first automation** (single JSON object on stdout, no ANSI escape sequences):

```bash
python3 tool_cli.py list
python3 tool_cli.py invoke figure_audit --args-file request.json > result.json
cat request.json | python3 tool_cli.py invoke figure_audit --args-file - > result.json
```

To generate a **standalone offline UI report**:

```bash
python3 tool_cli.py invoke figure_audit --args '{"recipe":"recipes/accessible-line-chart.yaml","profile":"presentation"}' --format html --output output/tool-inspection.html
```

Open the resulting HTML file locally. It is a static report; it does not fetch content, execute JavaScript, host a server or provide live agent control.

The CLI resolves the requested `--output` against the explicit request/plan and recognized input-file arguments. Otherwise it writes a temporary sibling and replaces the report path atomically; an existing unrelated destination may be replaced. Use an authorized scratch/report location, not governed inputs or historical records. The guard is not a filesystem sandbox or a guarantee against concurrent filesystem changes.

## Programmatic Agent binding (no vendor SDK needed)

```python
import json
from agent_tools import tool_definitions, execute_tool_call

definitions = tool_definitions()  # agent/model-side function declarations
assert len(definitions) == 2

# The caller chooses an allowlisted function and supplies validated arguments.
name = "figure_audit"
arguments = { "recipe": "recipes/accessible-line-chart.yaml", "profile": "presentation" }
result = execute_tool_call(name, arguments)
assert result["tool"] == name
print(json.dumps(result, ensure_ascii=False))
```

Stringified JSON arguments are also supported for provider-neutral function-call transport, but there is no built-in provider loop, approval policy, retry orchestration or MCP protocol conformance.

## Agent plan harness: human collaboration and bounded execution

`agent_plan.run_plan(plan, approved=False)` preflights a caller-authored plan of **1–16** allowlisted tool calls without invoking any tool. It returns `APPROVAL_REQUIRED` with the proposed arguments. Unknown tool names, invalid arguments, unexpected keys or more than 16 steps are rejected before execution.

```json
{
  "purpose": "review declared local research assets",
  "on_error": "stop",
  "steps": [
    {"tool": "figure_audit",
     "arguments": {"recipe":"recipes/accessible-line-chart.yaml","profile":"presentation"}}
  ]
}
```

Save this object as `plan.json`, then review before explicitly approving:

```bash
python3 tool_cli.py plan --plan-file plan.json --format text
python3 tool_cli.py plan --plan-file plan.json --approve --format json
python3 tool_cli.py plan --plan-file plan.json --approve --format html --output output/approved-plan.html
python3 -m unittest tests.test_agent_plan -v
```

`--approve` is **caller-granted approval, not authenticated human identity or remote authorization**. It is deliberately opt-in. On execution, each step returns its own original tool envelope; a failed domain check is retained as a failed step. `on_error: stop` is the default; `continue` must be specified explicitly. No hidden retries, parallel branches, autonomous model reasoning, durable execution, background scheduling or arbitrary shell are implied.

The Agent plan is a narrow caller-to-tool **Harness**, not a replacement for `epistemic-pipeline`'s native StateMachineEngine nor an MCP host. A caller that requires persistent state must separately store and validate the returned JSON.

## Stable result contract

```json
{
  "profile": "sci-render-kit/tool-adapter",
  "tool": "an-allowlisted-tool",
  "status": "ok",
  "result": {},
  "error": null,
  "scientific_validity_claim": false,
  "remote_provider_called": false
}
```

The execution status reports whether **tool invocation succeeded**, not whether domain findings passed. For CLI automation, exit 0 means the requested operation returned `status: ok` without a domain-failure predicate. For `list` or `describe`, this is catalog or description success, not tool execution. Exit 1 includes invocation errors, domain failures, and an unapproved plan (`status: approval_required`, `APPROVAL_REQUIRED`), which invokes no tools. Exit 2 means the requested output could not be written, including an input-path collision. Error responses include `error.code` such as `UNKNOWN_TOOL`, `INVALID_ARGUMENT` or `EXECUTION_FAILED`. Failures are valid evidence and must not be rewritten into successes.

`figure_audit` is a pre-render inspect-only tool and is **not** a wrapper claiming `sci_render.py` end-to-end rendering. For actual generated PNG/SVG/PDF evidence, use the repository-owned `python3 sci_render.py ...` CLI with the existing backend contracts. A `check_status:failed` result means project predicates failed, not scientific falsehood. Accessible cue contracts do not constitute WCAG certification.

## UI style and accessibility scope

The console shares a single visual language across all three repositories:

| Surface | Design | Reliability boundary |
|---|---|---|
| `--format json` | stable key structure, machine-readable, no decorative output | interpret the operation status and domain findings separately; neither certifies scientific truth |
| `--format text` | compact cyan console frame; CATALOG LISTED, TOOL DESCRIBED, NEEDS APPROVAL, EXECUTED, PLAN EXECUTED or CHECK FAILED | ANSI only for interactive TTY, removable with `--no-color` or `NO_COLOR` |
| `--format html` | navy/teal editorial style, responsive cards, system typography, auto light/dark mode, readable monospace blocks | local static HTML with escaped user data and **no scripts** |

Color is never the only status indicator. A result can be `EXECUTED` while its research/diagnostic meaning stays bounded; a human should still review the original evidence and source.

## Test and operational verification

```bash
python3 -m unittest tests.test_tool_cli -v
python3 tool_cli.py list
python3 tool_cli.py list --format html --output output/tool-catalog.html
```

These are executable instructions, **not a claim that any runner, GitHub Actions, security review or independent reproduction passed**. The adapter is optional and deliberately does not alter the canonical scientific/runtime paths.

For the three-repository chain, produce upstream artifact/claim/figure sidecars with each repository's native runtime first; then use these explicit read/transfer tools for portable handoffs. There are no hidden direct cross-repository imports, shared secrets, or automatic promotion of source evidence into scientific truth.

## Offline tri-repository Evidence Console (optional)

Open `ui/tri_repo_console.html` in a local browser and select a JSON file generated by any of the three repository Tool CLIs. It supports the canonical `<repo>/tool-adapter` envelopes, including `agent_plan` preview/step results, and retains support for older `<repo>/tool-execution`, `<repo>/agent-plan` and `<repo>/tool-catalog` observation shapes. It does not silently upgrade evidence, execute approvals or make network requests.

This is separate from `tool_cli.py --format html`: the CLI generates a static single-run report, while the file-import viewer displays locally supplied JSON receipts. The [style and interaction contract](TOOL_UI_STYLE.md) describes visual tokens, keyboard semantics, trust boundaries, and missing browser visual QA.
