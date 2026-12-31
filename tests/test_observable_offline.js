#!/usr/bin/env node
/* Offline packaging contract test: local-byte identity, not browser/JS library conformance. */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');
const {execFileSync, spawnSync} = require('node:child_process');

const ROOT = path.resolve(__dirname, '..');
function hash(file) {
  return 'sha256:' + crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
}
function run(recipe, args = []) {
  return execFileSync(process.execPath, [
    'backends/observable_adapter.js', 'render', recipe, '--profile', 'presentation', ...args
  ], {cwd: ROOT, encoding: 'utf8', stdio: 'pipe'});
}
function makeRecipe(root, name, accessibility = {}) {
  const file = path.join(root, name + '.yaml');
  const outputDir = path.join(root, 'output');
  fs.writeFileSync(file, [
    'id: offline-test',
    'type: line-chart',
    'data:',
    '  series: [1, 2]',
    'aesthetics: {}',
    'accessibility: ' + JSON.stringify(accessibility),
    'output:',
    '  dir: ' + JSON.stringify(outputDir),
    '  filename: ' + name + '.html',
    '  format: html'
  ].join('\n') + '\n', 'utf8');
  return {file, outputDir};
}
const root = fs.mkdtempSync(path.join(os.tmpdir(), 'sci-render-offline-'));
try {
  const assets = path.join(root, 'assets');
  fs.mkdirSync(assets);
  const d3 = path.join(assets, 'd3.min.js');
  const plot = path.join(assets, 'plot.umd.min.js');
  // Deliberate dummy byte fixtures: no claim that actual Plot/D3 ran in a browser.
  fs.writeFileSync(d3, 'window.d3 = {};\n', 'utf8');
  fs.writeFileSync(plot, 'window.Plot = {};\n', 'utf8');

  const accessibility = {
    alt_text: 'Rates "A" & "B"',
    long_description: 'Series A & B: 1 < 2.\nThe maximum is 2.'
  };
  function checkDescription(html) {
    assert.ok(html.includes('<div id="chart" role="img" aria-label="Rates &quot;A&quot; &amp; &quot;B&quot;" aria-describedby="chart-description"></div>'));
    assert.ok(html.includes('<p id="chart-description">Series A &amp; B: 1 &lt; 2.\nThe maximum is 2.</p>'));
    assert.equal((html.match(/id="chart-description"/g) || []).length, 1);
  }

  const offline = makeRecipe(root, 'offline', accessibility);
  run(offline.file, ['--offline-assets', assets]);
  const html = fs.readFileSync(path.join(offline.outputDir, 'offline.html'), 'utf8');
  assert.ok(html.includes('offline.d3.min.js'));
  assert.ok(html.includes('offline.plot.umd.min.js'));
  assert.ok(html.includes('const Plot = window.Plot'));
  assert.ok(!html.includes('cdn.jsdelivr.net'));
  checkDescription(html);
  const manifest = JSON.parse(fs.readFileSync(path.join(offline.outputDir, 'offline.manifest.json'), 'utf8'));
  assert.equal(manifest.offline_assets_copied, true);
  assert.equal(manifest.external_dependencies.length, 2);
  for (const dep of manifest.external_dependencies) {
    assert.equal(dep.required_at_view_time, false);
    assert.equal(dep.bundled_in_output, true);
    assert.equal(dep.version_verified, false);
    assert.equal(dep.version, null);
    assert.equal(dep.file_sha256, hash(path.join(offline.outputDir, dep.file)));
  }

  const originalHtml = html;
  fs.writeFileSync(plot, 'window.Plot = {changed: true};\n', 'utf8');
  const refused = spawnSync(process.execPath, [
    'backends/observable_adapter.js', 'render', offline.file,
    '--offline-assets', assets
  ], {cwd: ROOT, encoding: 'utf8'});
  assert.notEqual(refused.status, 0, 'conflicting bundle copy must fail');
  assert.ok(refused.stderr.includes('different bytes'));
  assert.equal(fs.readFileSync(path.join(offline.outputDir, 'offline.html'), 'utf8'), originalHtml);

  const online = makeRecipe(root, 'online', accessibility);
  run(online.file);
  const onlineHtml = fs.readFileSync(path.join(online.outputDir, 'online.html'), 'utf8');
  assert.ok(onlineHtml.includes('cdn.jsdelivr.net'));
  checkDescription(onlineHtml);
  const onlineManifest = JSON.parse(fs.readFileSync(path.join(online.outputDir, 'online.manifest.json'), 'utf8'));
  assert.equal(onlineManifest.offline_assets_copied, false);
  assert.equal(onlineManifest.external_dependencies[0].required_at_view_time, true);
  for (const [name, settings] of [['legacy', {}], ['blank', {long_description: '   '}]]) {
    const fixture = makeRecipe(root, name, settings);
    run(fixture.file);
    const result = fs.readFileSync(path.join(fixture.outputDir, name + '.html'), 'utf8');
    assert.ok(result.includes('id="chart" role="img" aria-label="offline-test"'));
    assert.ok(!result.includes('aria-describedby'));
    assert.ok(!result.includes('id="chart-description"'));
  }
  for (const [name, literal] of [['nan', '.nan'], ['pos-inf', '.inf'], ['neg-inf', '-.inf']]) {
    const fixture = makeRecipe(root, name);
    fs.writeFileSync(fixture.file, fs.readFileSync(fixture.file, 'utf8').replace('[1, 2]', '[1, ' + literal + ']'));
    const result = spawnSync(process.execPath, [
      'backends/observable_adapter.js', 'render', fixture.file, '--profile', 'presentation'
    ], {cwd: ROOT, encoding: 'utf8'});
    assert.notEqual(result.status, 0);
    assert.ok(result.stderr.includes('/recipe/data/series/1'));
    assert.ok(!fs.existsSync(path.join(fixture.outputDir, name + '.html')));
    assert.ok(!fs.existsSync(path.join(fixture.outputDir, name + '.manifest.json')));
  }
  const explicitNull = makeRecipe(root, 'explicit-null');
  fs.writeFileSync(explicitNull.file, fs.readFileSync(explicitNull.file, 'utf8').replace('[1, 2]', '[1, null]'));
  run(explicitNull.file);
  assert.ok(fs.readFileSync(path.join(explicitNull.outputDir, 'explicit-null.html'), 'utf8').includes('"y":null'));
  console.log(JSON.stringify({tests: ['offline', 'no-remote-import', 'byte-identities', 'conflicting-output-rejected', 'online-default', 'offline-description', 'online-description', 'absent-description', 'blank-description', 'nan-rejected', 'positive-infinity-rejected', 'negative-infinity-rejected', 'explicit-null-preserved'], passed: 13}));
} finally {
  fs.rmSync(root, {recursive: true, force: true});
}
