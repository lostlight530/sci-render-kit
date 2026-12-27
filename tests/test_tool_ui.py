#!/usr/bin/env python3
"""Static offline UI contract checks (not visual/browser accessibility certification)."""
import shutil
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "ui/tri_repo_console.html"


class Elements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.viewport = False
        self.external_scripts = []
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            self.ids.append(data["id"])
        if tag == "meta" and data.get("name") == "viewport":
            self.viewport = True
        if tag == "script" and data.get("src"):
            self.external_scripts.append(data["src"])


class TestOfflineUI(unittest.TestCase):
    def test_static_document_and_upload_semantics(self):
        content = UI.read_text(encoding="utf-8")
        parser = Elements()
        parser.feed(content)
        self.assertTrue(parser.viewport)
        self.assertFalse(parser.external_scripts)
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        for element in ("drop", "file", "repo", "status", "count", "steps", "raw"):
            self.assertIn(element, parser.ids)
        self.assertIn("textContent", content)
        self.assertNotIn(".innerHTML", content)
        self.assertNotIn("fetch(", content)
        self.assertIn("focus-visible", content)
        self.assertIn("tool-adapter", content)
        self.assertIn("step_results", content)
        self.assertIn("approval_required", content)
        self.assertIn("item.function?.name", content)
        self.assertNotIn("<nav", content)
        self.assertIn('<ul class="sections">', content)
        self.assertIn('aria-label="控制台内容概览"', content)

    def test_description_is_metadata_and_failed_adapter_has_unknown_execution_count(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js not installed; UI state check optional")
        from agent_tools import PROFILE, TOOL_SPECS
        import json

        name = "figure_audit"
        descriptor = {"profile": PROFILE, "tool": name, "status": "ok",
                      "result": TOOL_SPECS[name], "error": None,
                      "scientific_validity_claim": False, "remote_provider_called": False}
        failure = {**descriptor, "status": "error", "result": None,
                   "error": {"code": "UNKNOWN_TOOL"}}
        harness = r"""
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const script = fs.readFileSync(process.argv[1], "utf8").split("<script>", 2)[1].split("</script>", 1)[0];
const elements = new Map();
function createElement() {
  return {textContent: "", addEventListener() {}, click() {}, replaceChildren() {}, append() {},
    classList: {add() {}, remove() {}}};
}
function element(id) {
  if (!elements.has(id)) elements.set(id, createElement());
  return elements.get(id);
}
const context = {document: {getElementById: element, createElement}};
vm.createContext(context);
vm.runInContext(script, context);
const render = vm.runInContext("render", context);
const [descriptor, failed] = JSON.parse(process.argv[2]);
render(descriptor, "description.json");
assert.equal(element("count").textContent, "0");
assert.equal(element("status").textContent, "described");
assert.deepEqual(JSON.parse(element("raw").textContent), descriptor);
render(failed, "failure.json");
assert.equal(element("count").textContent, "—");
assert.equal(element("status").textContent, "error");
assert.deepEqual(JSON.parse(element("raw").textContent), failed);
"""
        result = subprocess.run([node, "-e", harness, str(UI), json.dumps([descriptor, failure])],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_inline_javascript_parses_when_node_available(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js not installed; UI JS parse check optional")
        source = UI.read_text(encoding="utf-8").split("<script>", 1)[1].split("</script>", 1)[0]
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "console.js"
            path.write_text(source, encoding="utf-8")
            result = subprocess.run([node, "--check", str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)


    def test_failed_import_clears_prior_receipt(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js not installed; UI state check optional")
        harness = r'''
const fs = require("node:fs");
const vm = require("node:vm");
const html = fs.readFileSync(process.argv[1], "utf8");
const script = html.split("<script>", 2)[1].split("</script>", 1)[0];
const elements = new Map();
function element(id) {
  if (!elements.has(id)) elements.set(id, {
    textContent: "", addEventListener() {}, click() {},
    classList: {add() {}, remove() {}},
  });
  return elements.get(id);
}
const context = {document: {getElementById: element}};
vm.createContext(context);
vm.runInContext(script, context);
for (const id of ["repo", "source", "origin", "raw"]) {
  element(id).textContent = "stale-" + id;
}
vm.runInContext('showError("invalid JSON")', context);
const expected = {
  repo: "未加载", status: "读取失败", steps: "invalid JSON", count: "—",
  source: "尚未读取 JSON", origin: "本地文件", raw: "没有导入记录",
};
for (const [id, value] of Object.entries(expected)) {
  if (element(id).textContent !== value) {
    process.stderr.write(id + " retains " + JSON.stringify(element(id).textContent) + "\n");
    process.exitCode = 1;
  }
}
'''
        result = subprocess.run(
            [node, "-e", harness, str(UI)], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


    def test_latest_import_owns_display_state(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js not installed; UI state check optional")
        harness = r"""
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const script = fs.readFileSync(process.argv[1], "utf8").split("<script>", 2)[1].split("</script>", 1)[0];
const elements = new Map();
function createElement() {
  return {textContent: "", addEventListener() {}, click() {}, replaceChildren() {}, append() {},
    classList: {add() {}, remove() {}}};
}
function element(id) {
  if (!elements.has(id)) elements.set(id, createElement());
  return elements.get(id);
}
const context = {document: {getElementById: element, createElement}};
vm.createContext(context);
vm.runInContext(script, context);
const read = vm.runInContext("read", context);
const receipt = JSON.stringify({profile: "sci-render-kit/tool-execution", status: "success", tool: "fixture"});
function delayed(name) {
  let resolve, reject;
  const promise = new Promise((res, rej) => {resolve = res; reject = rej});
  return {file: {name, size: 100, text: () => promise}, resolve, reject};
}
async function check() {
  const failures = [];
  const capture = (label, fn) => {try {fn()} catch (err) {failures.push(label + ": " + err.message)}};
  // A slower earlier successful read must not replace a newer successful file.
  let old = delayed("old.json");
  let oldResult = read(old.file);
  await read({name: "new.json", size: 100, text: async () => receipt});
  assert.equal(element("source").textContent, "new.json");
  old.resolve(receipt);
  await oldResult;
  capture("older success vs latest success", () => assert.equal(element("source").textContent, "new.json"));

  // A stale successful read must not clear the latest invalid-JSON result.
  old = delayed("older.json");
  oldResult = read(old.file);
  await read({name: "invalid.json", size: 100, text: async () => "{invalid"});
  assert.equal(element("status").textContent, "读取失败");
  old.resolve(receipt);
  await oldResult;
  capture("older success vs latest parse failure", () => {
    assert.equal(element("status").textContent, "读取失败");
    assert.equal(element("source").textContent, "尚未读取 JSON");
  });

  // A stale failed read must not erase the latest successful result.
  old = delayed("rejected.json");
  oldResult = read(old.file);
  await read({name: "current.json", size: 100, text: async () => receipt});
  old.reject(new Error("old read failed"));
  await oldResult;
  capture("older failure vs latest success", () => {
    assert.equal(element("status").textContent, "success");
    assert.equal(element("source").textContent, "current.json");
  });

  // Selecting an oversize file supersedes a still-pending earlier read.
  old = delayed("pending.json");
  oldResult = read(old.file);
  await read({name: "large.json", size: 2 * 1024 * 1024 + 1, text: () => {throw Error("oversize file read")}});
  assert.equal(element("steps").textContent, "文件超过 2 MB 上限");
  old.resolve(receipt);
  await oldResult;
  capture("older success vs latest oversize rejection", () => {
    assert.equal(element("status").textContent, "读取失败");
    assert.equal(element("steps").textContent, "文件超过 2 MB 上限");
  });
  assert.deepEqual(failures, []);
}
check().catch(error => {console.error(error); process.exitCode = 1});
"""
        result = subprocess.run(
            [node, "-e", harness, str(UI)], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
