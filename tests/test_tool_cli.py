#!/usr/bin/env python3
"""Contract tests for the opt-in, allowlisted local Tool/CLI/Agent surface."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent_tools import PROFILE, list_tool_names, tool_definitions, execute_tool_call
from tool_cli import _html_report, _human
from core.communication_transfer import build_communication_transfer


ROOT = Path(__file__).resolve().parents[1]


class TestToolContract(unittest.TestCase):
    def test_communication_transfer_binds_parsed_bytes_during_source_replacement(self):
        original = json.dumps({
            "profile": "sci-render-kit/figure-evidence", "figure_id": "original-身份",
        }, ensure_ascii=False, indent=2).replace("\n", "\r\n").encode("utf-8")
        replacement = json.dumps({
            "profile": "sci-render-kit/figure-evidence", "figure_id": "replacement",
        }).encode("utf-8")
        expected_digest = "sha256:" + hashlib.sha256(original).hexdigest()
        replacement_digest = "sha256:" + hashlib.sha256(replacement).hexdigest()
        real_loads = json.loads
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "source.json"
            alternate = Path(td) / "replacement.json"
            for replace_after_parse in (False, True):
                with self.subTest(replace_after_parse=replace_after_parse):
                    source.write_bytes(original)
                    alternate.write_bytes(replacement)

                    def load_then_replace(*args, **kwargs):
                        parsed = real_loads(*args, **kwargs)
                        if replace_after_parse:
                            alternate.replace(source)
                        return parsed

                    # Inject the replacement after parsing without mocking file I/O.
                    with patch("core.communication_transfer.json.loads", side_effect=load_then_replace):
                        result = build_communication_transfer(source)
                    record = result["source_figure_evidence"]
                    self.assertEqual(record["figure_id"], "original-身份")
                    self.assertEqual(record["file_sha256"], expected_digest)
                    self.assertNotEqual(record["file_sha256"], replacement_digest)
                    self.assertEqual(source.read_bytes(), replacement if replace_after_parse else original)

    def test_registry_declarations_are_allowlisted(self):
        declarations = tool_definitions()
        names = [item["function"]["name"] for item in declarations]
        self.assertEqual(sorted(names), list_tool_names())
        self.assertEqual(len(names), 2)
        for item in declarations:
            schema = item["function"]["parameters"]
            self.assertEqual(item["type"], "function")
            self.assertFalse(schema["additionalProperties"])

    def test_unknown_and_invalid_arguments_fail_closed(self):
        unknown = execute_tool_call("arbitrary_python", {})
        self.assertEqual(unknown["error"]["code"], "UNKNOWN_TOOL")
        self.assertFalse(unknown["remote_provider_called"])
        self.assertFalse(unknown["scientific_validity_claim"])
        name = list_tool_names()[0]
        malformed = execute_tool_call(name, "{broken")
        self.assertEqual(malformed["error"]["code"], "INVALID_ARGUMENT")
        hidden = execute_tool_call(name, {"unsafe_cmd": "rm -rf /"})
        self.assertEqual(hidden["error"]["code"], "INVALID_ARGUMENT")

    def test_cli_registry_machine_json_and_offline_html(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tool_cli.py"), "list"],
            text=True, capture_output=True, check=True, cwd=ROOT,
        )
        parsed = json.loads(proc.stdout)
        self.assertEqual(parsed["profile"], PROFILE)
        self.assertEqual(len(parsed["result"]["tools"]), 2)
        self.assertNotIn("\x1b", proc.stdout)
        self.assertEqual(proc.stderr, "")
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "report.html"
            proc = subprocess.run(
                [sys.executable, str(ROOT / "tool_cli.py"), "list",
                 "--format", "html", "--output", str(path)],
                text=True, capture_output=True, check=True, cwd=ROOT,
            )
            self.assertEqual(proc.stdout, "")
            report = path.read_text(encoding="utf-8")
            self.assertIn("<!doctype html>", report)
            self.assertIn("@media(prefers-color-scheme:dark)", report)
            self.assertNotIn("<script", report)
            malicious = _html_report({"profile": PROFILE, "tool": "<script>alert(1)</script>",
                                      "status": "error", "result": None, "error": None})
            self.assertNotIn("<script>alert(1)</script>", malicious)
            self.assertIn("&lt;script&gt;", malicious)
            self.assertNotIn("\x1b", _human(parsed, color=False))

    def test_read_only_catalog_and_description_labels_preserve_machine_result(self):
        from html import escape
        from agent_tools import TOOL_SPECS

        name = list_tool_names()[0]
        for command, expected, result in (
            (["list"], "CATALOG LISTED", {"tools": tool_definitions()}),
            (["describe", name], "TOOL DESCRIBED", TOOL_SPECS[name]),
        ):
            with self.subTest(command=command):
                def run(format_name):
                    return subprocess.run(
                        [sys.executable, str(ROOT / "tool_cli.py"), *command,
                         "--format", format_name, "--no-color"],
                        text=True, capture_output=True, cwd=ROOT,
                    )

                machine, terminal, report = (run(fmt) for fmt in ("json", "text", "html"))
                for proc in (machine, terminal, report):
                    self.assertEqual(proc.returncode, 0, proc.stderr)
                payload = json.loads(machine.stdout)
                self.assertEqual(payload, {
                    "profile": PROFILE, "tool": name if command[0] == "describe" else None,
                    "status": "ok", "result": result, "error": None,
                    "scientific_validity_claim": False, "remote_provider_called": False,
                })
                self.assertEqual(terminal.stdout.splitlines()[1], "│  " + expected)
                self.assertEqual(json.loads("\n".join(terminal.stdout.splitlines()[5:])), result)
                self.assertIn(f'>{expected}</div>', report.stdout)
                self.assertIn("No tool invocation", report.stdout)
                self.assertIn(escape(json.dumps(payload, ensure_ascii=False, indent=2,
                                                 sort_keys=True)), report.stdout)

    def test_cli_operation_labels_distinguish_execution_approval_and_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            tool = "figure_audit"
            arguments = {"recipe": str(ROOT / "recipes" / "accessible-line-chart.yaml"),
                         "profile": "ieee"}
            plan = json.dumps({"steps": [{"tool": tool, "arguments": arguments}]})
            operations = (
                (["invoke", tool, "--args", json.dumps(arguments)], None, "EXECUTED", 0),
                (["invoke", tool, "--args", json.dumps({**arguments, "profile": "nature"})],
                 None, "CHECK FAILED", 1),
                (["plan"], plan, "NEEDS APPROVAL", 1),
                (["plan", "--approve"], plan, "PLAN EXECUTED", 0),
                (["describe", "unknown_tool_for_display_test"], None, "CHECK FAILED", 1),
                (["invoke", tool, "--args", '{"unexpected":true}'], None, "CHECK FAILED", 1),
            )
            for command, stdin, expected, exit_code in operations:
                with self.subTest(command=command):
                    for fmt in ("json", "text", "html"):
                        proc = subprocess.run(
                            [sys.executable, str(ROOT / "tool_cli.py"), *command,
                             "--format", fmt, "--no-color"],
                            input=stdin, text=True, capture_output=True, cwd=ROOT,
                        )
                        self.assertEqual(proc.returncode, exit_code, proc.stdout + proc.stderr)
                        if fmt == "json":
                            payload = json.loads(proc.stdout)
                            self.assertNotIn("command", payload)
                            self.assertNotIn("presentation_label", payload)
                            self.assertFalse(payload["scientific_validity_claim"])
                            if expected == "NEEDS APPROVAL":
                                self.assertFalse(payload["result"]["executed"])
                            elif expected == "PLAN EXECUTED":
                                self.assertTrue(payload["result"]["executed"])
                        elif fmt == "text":
                            self.assertEqual(proc.stdout.splitlines()[1], "│  " + expected)
                        else:
                            self.assertIn(f'>{expected}</div>', proc.stdout)

    def test_cli_invalid_arguments_machine_failure(self):
        name = list_tool_names()[0]
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tool_cli.py"), "invoke", name,
             "--args", '{"unexpected":true}'],
            text=True, capture_output=True, cwd=ROOT,
        )
        self.assertEqual(proc.returncode, 1)
        parsed = json.loads(proc.stdout)
        self.assertEqual(parsed["error"]["code"], "INVALID_ARGUMENT")


    def test_cli_output_cannot_replace_source_or_request_inputs(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "source.json"
            source.write_text("{\"profile\":\"sci-render-kit/figure-evidence\"}", encoding="utf-8")
            original = source.read_bytes()
            arguments = {"figure_evidence": str(source)}
            request_file = Path(temp) / "request.json"
            request_file.write_text(json.dumps(arguments), encoding="utf-8")
            request_original = request_file.read_bytes()
            base = [sys.executable, str(ROOT / "tool_cli.py"), "invoke", "communication_transfer"]
            for options, destination in (
                (["--args", json.dumps(arguments)], source),
                (["--args-file", str(request_file)], request_file),
            ):
                completed = subprocess.run(
                    base + options + ["--output", str(destination)],
                    cwd=ROOT, text=True, capture_output=True,
                )
                self.assertEqual(completed.returncode, 2, completed.stderr)
                self.assertIn("must not overwrite an input file", completed.stderr)
                self.assertEqual(source.read_bytes(), original)
                self.assertEqual(request_file.read_bytes(), request_original)

            plan_file = Path(temp) / "plan.json"
            plan_file.write_text(json.dumps({"steps": [
                {"tool": "communication_transfer", "arguments": arguments}
            ]}), encoding="utf-8")
            plan_original = plan_file.read_bytes()
            preview = subprocess.run(
                [sys.executable, str(ROOT / "tool_cli.py"), "plan",
                 "--plan-file", str(plan_file), "--output", str(plan_file)],
                cwd=ROOT, text=True, capture_output=True,
            )
            self.assertEqual(preview.returncode, 2, preview.stderr)
            self.assertIn("must not overwrite an input file", preview.stderr)
            self.assertEqual(plan_file.read_bytes(), plan_original)
            self.assertEqual(source.read_bytes(), original)



class TestRepoIntegration(unittest.TestCase):
    def test_real_recipe_audit_remains_nonrendering(self):
        value = execute_tool_call("figure_audit",
            {"recipe": str(ROOT / "recipes" / "accessible-line-chart.yaml"),
             "profile": "nature"})
        self.assertEqual(value["status"], "ok", value.get("error"))
        self.assertFalse(value["result"]["render_performed"])
        self.assertFalse(value["result"]["scientific_validity_claim"])
        self.assertIn(value["result"]["check_status"], {"observed", "failed"})

    def test_invalid_recipe_schema_is_structured_cli_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            invalid_recipe = Path(folder) / "invalid.yaml"
            invalid_recipe.write_text(
                "id: deliberately-missing-required-fields\n", encoding="utf-8"
            )
            args = {"recipe": str(invalid_recipe), "profile": "nature"}
            receipt = execute_tool_call("figure_audit", args)
            self.assertEqual(receipt["status"], "error", receipt)
            self.assertEqual(receipt["error"]["code"], "EXECUTION_FAILED")
            self.assertIn("schema validation failed", receipt["error"]["message"])
            proc = subprocess.run(
                [sys.executable, str(ROOT / "tool_cli.py"), "invoke",
                 "figure_audit", "--args", json.dumps(args)],
                cwd=ROOT, capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 1, proc.stdout)
            self.assertFalse(proc.stderr, proc.stderr)
            cli_receipt = json.loads(proc.stdout)
            self.assertEqual(cli_receipt["status"], "error")
            self.assertEqual(cli_receipt["error"]["code"], "EXECUTION_FAILED")

    def test_transfer_malformed_bindings_fail_without_silent_loss(self):
        malformed_bindings = [
            {"visual_ref": "series:one", "claim_refs": ["claim-1"]},
            ["unexpected"],
            [{"visual_ref": "series:one"}, None],
            "incorrect-type",
            False,
        ]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "bindings.evidence.json"
            for bindings in malformed_bindings:
                with self.subTest(bindings=bindings):
                    path.write_text(json.dumps({
                        "profile": "sci-render-kit/figure-evidence",
                        "claim_communication": {"bindings": bindings},
                    }), encoding="utf-8")
                    response = execute_tool_call(
                        "communication_transfer", {"figure_evidence": str(path)}
                    )
                    self.assertEqual(response["status"], "error", response)
                    self.assertEqual(response["error"]["code"], "EXECUTION_FAILED")
                    self.assertIn("claim_communication.bindings",
                                  response["error"]["message"])
                    self.assertFalse(response["scientific_validity_claim"])

            path.write_text(json.dumps({
                "profile": "sci-render-kit/figure-evidence",
                "claim_communication": {"bindings": {"visual_ref": "series:one"}},
            }), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "tool_cli.py"), "invoke",
                 "communication_transfer", "--args",
                 json.dumps({"figure_evidence": str(path)})],
                cwd=ROOT, capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 1, proc.stdout)
            self.assertEqual(proc.stderr, "")
            self.assertEqual(json.loads(proc.stdout)["error"]["code"],
                             "EXECUTION_FAILED")

    def test_transfer_rejects_nonfinite_nested_values_without_replacing_output(self):
        from core.communication_transfer import build_communication_transfer, write_communication_transfer

        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "figure.evidence.json"
            output = Path(temp) / "transfer.json"
            output.write_text("PRESERVE", encoding="utf-8")
            for literal in ("NaN", "Infinity", "-Infinity", "1e999"):
                with self.subTest(literal=literal):
                    raw = ('{"profile":"sci-render-kit/figure-evidence",'
                           '"uncertainty":{"kind":"heuristic-bound","bounds":{"upper":'
                           + literal + '}}}')
                    source.write_text(raw, encoding="utf-8")
                    result = execute_tool_call("communication_transfer", {"figure_evidence": str(source)})
                    self.assertEqual(result["status"], "error")
                    self.assertEqual(result["error"]["code"], "EXECUTION_FAILED")
                    self.assertIn("/figure_evidence/uncertainty/bounds/upper", result["error"]["message"])
                    with self.assertRaises(ValueError):
                        build_communication_transfer(source)
                    self.assertEqual(source.read_text(encoding="utf-8"), raw)
                    self.assertEqual(output.read_text(encoding="utf-8"), "PRESERVE")
            with self.assertRaises(ValueError):
                write_communication_transfer({"uncertainty": {"upper": float("inf")}}, output)
            self.assertEqual(output.read_text(encoding="utf-8"), "PRESERVE")
            source.write_text('{"profile":"sci-render-kit/figure-evidence","uncertainty":{"upper":null}}',
                              encoding="utf-8")
            self.assertIsNone(build_communication_transfer(source)["uncertainty"]["upper"])

    def test_transfer_rejects_lossy_claim_refs_and_inference_flags(self):
        malformed = [
            ("claim_refs", "claim-1"),
            ("claim_refs", [None]),
            ("claim_refs", [7]),
            ("claim_refs", [" "]),
            ("inferred_bindings", "false"),
            ("inferred_bindings", None),
        ]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "figure.evidence.json"
            for field, value in malformed:
                with self.subTest(field=field, value=value):
                    path.write_text(json.dumps({
                        "profile": "sci-render-kit/figure-evidence",
                        "claim_communication": {field: value},
                    }), encoding="utf-8")
                    original = path.read_bytes()
                    response = execute_tool_call(
                        "communication_transfer", {"figure_evidence": str(path)}
                    )
                    self.assertEqual(response["status"], "error", response)
                    self.assertEqual(response["error"]["code"], "EXECUTION_FAILED")
                    self.assertIn(f"claim_communication.{field}", response["error"]["message"])
                    proc = subprocess.run(
                        [sys.executable, str(ROOT / "tool_cli.py"), "invoke",
                         "communication_transfer", "--args",
                         json.dumps({"figure_evidence": str(path)})],
                        cwd=ROOT, capture_output=True, text=True,
                    )
                    self.assertEqual(proc.returncode, 1, proc.stdout)
                    self.assertEqual(proc.stderr, "")
                    self.assertEqual(json.loads(proc.stdout)["error"]["code"], "EXECUTION_FAILED")
                    self.assertEqual(path.read_bytes(), original)

            for fields, expected in (
                ({"claim_refs": ["c1", "c1", "c2"], "inferred_bindings": False}, ["c1", "c2"]),
                ({"claim_refs": None}, []),
            ):
                path.write_text(json.dumps({
                    "profile": "sci-render-kit/figure-evidence",
                    "claim_communication": fields,
                }), encoding="utf-8")
                response = execute_tool_call(
                    "communication_transfer", {"figure_evidence": str(path)}
                )
                self.assertEqual(response["status"], "ok", response)
                transfer = response["result"]
                self.assertEqual(transfer["claim_communication"]["claim_refs"], expected)
                self.assertEqual(transfer["transfer_coverage"]["claim_ref_count"], len(expected))
                self.assertIs(transfer["claim_communication"]["inferred_bindings"], False)
                self.assertFalse(transfer["scientific_validity_claim"])

    def test_transfer_preserves_valid_declared_bindings(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "valid-bindings.evidence.json"
            expected = [{"visual_ref": "series:one", "claim_refs": ["claim-1"]}]
            path.write_text(json.dumps({
                "profile": "sci-render-kit/figure-evidence",
                "claim_communication": {
                    "claim_refs": ["claim-1"], "bindings": expected,
                },
            }), encoding="utf-8")
            response = execute_tool_call(
                "communication_transfer", {"figure_evidence": str(path)}
            )
            self.assertEqual(response["status"], "ok", response)
            transfer = response["result"]
            self.assertEqual(transfer["claim_communication"]["bindings"], expected)
            self.assertEqual(transfer["transfer_coverage"]["binding_count"], 1)
            self.assertFalse(transfer["transfer_constraints"]["entailment_inherited"])
            self.assertFalse(transfer["scientific_validity_claim"])

    def test_transfer_rejects_nonobject_context_with_structured_failure(self):
        fields = (
            "claim_communication", "upstream_research", "uncertainty",
            "process_disclosure", "communication_audit", "runtime_validation",
            "reproducibility",
        )
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "malformed.evidence.json"
            for field in fields:
                for invalid in ([], ["unexpected"], "not-an-object", 7, False):
                    with self.subTest(field=field, invalid=invalid):
                        path.write_text(json.dumps({
                            "profile": "sci-render-kit/figure-evidence",
                            field: invalid,
                        }), encoding="utf-8")
                        response = execute_tool_call(
                            "communication_transfer", {"figure_evidence": str(path)}
                        )
                        self.assertEqual(response["status"], "error", response)
                        self.assertEqual(response["error"]["code"], "EXECUTION_FAILED")
                        self.assertIn(field, response["error"]["message"])
                        self.assertFalse(response["scientific_validity_claim"])

            path.write_text(json.dumps({
                "profile": "sci-render-kit/figure-evidence",
                "upstream_research": ["unexpected"],
            }), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "tool_cli.py"), "invoke",
                 "communication_transfer", "--args",
                 json.dumps({"figure_evidence": str(path)})],
                cwd=ROOT, capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 1, proc.stdout)
            self.assertEqual(proc.stderr, "")
            receipt = json.loads(proc.stdout)
            self.assertEqual(receipt["error"]["code"], "EXECUTION_FAILED")
            self.assertIn("upstream_research", receipt["error"]["message"])

    def test_transfer_accepts_valid_and_nullable_optional_context(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "valid.evidence.json"
            path.write_text(json.dumps({
                "profile": "sci-render-kit/figure-evidence",
                "claim_communication": {"claim_refs": ["claim-1"], "bindings": []},
                "upstream_research": {"claim_audit": {"ref": "local-audit"}},
                "uncertainty": None,
                "process_disclosure": {},
                "communication_audit": {},
                "runtime_validation": {},
                "reproducibility": {"level": "R1"},
            }), encoding="utf-8")
            response = execute_tool_call(
                "communication_transfer", {"figure_evidence": str(path)}
            )
            self.assertEqual(response["status"], "ok", response)
            record = response["result"]
            self.assertEqual(record["claim_communication"]["claim_refs"], ["claim-1"])
            self.assertEqual(record["upstream_research"]["claim_audit"]["ref"], "local-audit")
            self.assertTrue(record["transfer_coverage"]["reproducibility_context_present"])
            self.assertFalse(record["transfer_constraints"]["scientific_validity_inherited"])
            self.assertFalse(record["independent_reproduction_claim"])

    def test_transfer_wrong_source_and_bad_profile(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "wrong.json"
            path.write_text('{"profile":"wrong"}', encoding="utf-8")
            value = execute_tool_call("communication_transfer",
                                      {"figure_evidence": str(path)})
            self.assertEqual(value["status"], "error")
        invalid = execute_tool_call("figure_audit",
            {"recipe": str(ROOT / "recipes" / "accessible-line-chart.yaml"),
             "profile": "../invalid"})
        self.assertEqual(invalid["error"]["code"], "EXECUTION_FAILED")



    def test_handoff_cli_preserves_source_when_output_collides(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "source.json"
            original = json.dumps({"profile": "sci-render-kit/figure-evidence"}).encode("utf-8")
            source.write_bytes(original)
            command = [sys.executable, str(ROOT / "core" / "communication_transfer.py"), str(source)]
            rejected = subprocess.run(
                command + ["--output", str(source)],
                cwd=ROOT, capture_output=True, text=True,
            )
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("communication transfer output must not overwrite", rejected.stderr)
            self.assertEqual(source.read_bytes(), original)

            output = Path(temp) / "handoff.json"
            accepted = subprocess.run(
                command + ["--output", str(output)],
                cwd=ROOT, capture_output=True, text=True,
            )
            self.assertEqual(accepted.returncode, 0, accepted.stderr)
            self.assertTrue(output.is_file())
            self.assertEqual(source.read_bytes(), original)

    def test_handoff_cli_does_not_clobber_legacy_temp_name(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "handoff.json"
            source = Path(temp) / "handoff.json.tmp"
            original = json.dumps({"profile": "sci-render-kit/figure-evidence"}).encode("utf-8")
            source.write_bytes(original)
            command = [sys.executable, str(ROOT / "core" / "communication_transfer.py"), str(source)]
            completed = subprocess.run(
                command + ["--output", str(output)],
                cwd=ROOT, capture_output=True, text=True,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertTrue(output.is_file())
            self.assertEqual(source.read_bytes(), original)



    def test_maintenance_report_output_cannot_overwrite_inspected_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "maintenance").mkdir()
            config = root / "maintenance" / "cadence.yaml"
            config.write_text(json.dumps({
                "project_profile_prefix": "sci-render-kit/",
                "canonical_paths": [],
                "scan_paths": [],
                "forbidden_governance_paths": [],
                "history_patterns": [],
                "cadences": {"daily": {"calibration_max_age_days": 0}},
            }), encoding="utf-8")
            manifest = root / "MANIFEST.yaml"
            manifest.write_text('calibrated: "2026-10-01"\n', encoding="utf-8")
            existing = root / "research-notes.json"
            existing.write_text('{"private":"must survive"}', encoding="utf-8")

            command = [
                sys.executable, str(ROOT / "core" / "maintenance_cadence.py"),
                "daily", "--root", str(root), "--config", "maintenance/cadence.yaml",
                "--as-of", "2026-10-26",
            ]
            for protected in (config, manifest, existing):
                with self.subTest(protected=protected.name):
                    original = protected.read_bytes()
                    attempt = subprocess.run(
                        command + ["--output", str(protected)],
                        cwd=ROOT, capture_output=True, text=True,
                    )
                    self.assertNotEqual(attempt.returncode, 0)
                    self.assertIn("not an existing maintenance report", attempt.stderr)
                    self.assertEqual(protected.read_bytes(), original)

            report = root / "maintenance-report.json"
            for _ in range(2):
                allowed = subprocess.run(
                    command + ["--output", str(report)],
                    cwd=ROOT, capture_output=True, text=True,
                )
                self.assertEqual(allowed.returncode, 0, allowed.stderr)
                self.assertEqual(json.loads(report.read_text(encoding="utf-8"))["profile"],
                                 "sci-render-kit/maintenance-report")
            self.assertEqual(config.read_text(encoding="utf-8"),
                             json.dumps({
                                "project_profile_prefix": "sci-render-kit/",
                                "canonical_paths": [],
                                "scan_paths": [],
                                "forbidden_governance_paths": [],
                                "history_patterns": [],
                                "cadences": {"daily": {"calibration_max_age_days": 0}},
                             }))


if __name__ == "__main__":
    unittest.main()
