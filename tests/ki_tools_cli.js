// Werkzeug-Schnittstelle für Tests: ruft die NUR LESENDEN KI-Werkzeuge des Dashboards im Browser auf.
// Aufruf:  node tests/ki_tools_cli.js '[{"tool":"kennzahlen","args":{"publisher":["Delta"]}}]' [--rolle controlling]
//          node tests/ki_tools_cli.js --prompt [--rolle brand|controlling|gf]   (gibt die Systemanweisung aus)
//          --wissen <datei.json>  lädt eine Wissensbasis (Vorlesungsunterlagen) nur für diesen Aufruf – die Datei gehört nicht ins Repository
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const argv = process.argv.slice(2), ri = argv.indexOf('--rolle'), rolle = ri >= 0 ? argv[ri + 1] : 'controlling';
  const b = await chromium.launch(); const p = await b.newPage();
  await p.route(/^https?:/, r => r.abort());
  await p.goto('file://' + path.resolve(__dirname, '..', 'forecast_dashboard.html')); await p.waitForFunction(() => typeof KI_TOOLS !== 'undefined');
  await p.evaluate(r => { S.role = r; }, rolle);
  const wi = argv.indexOf('--wissen');
  if (wi >= 0) await p.evaluate(t => { KB = kbParse(t, 'Wissensbasis (Test)'); }, require('fs').readFileSync(argv[wi + 1], 'utf8'));
  if (argv.includes('--prompt')) { console.log(await p.evaluate(() => kiSystemPrompt())); await b.close(); return; }
  const calls = JSON.parse(argv[0] || '[]');
  const out = await p.evaluate(cs => cs.map(c => { const t = KI_TOOLS.find(x => x.name === c.tool); if (!t) return { tool: c.tool, fehler: 'unbekanntes Werkzeug; vorhanden: ' + KI_TOOLS.map(x => x.name).join(', ') };
    try { return { tool: c.tool, args: c.args || {}, ergebnis: t.execute(c.args || {}) }; } catch (e) { return { tool: c.tool, args: c.args || {}, fehler: e.message }; } }), calls);
  console.log(JSON.stringify(out));
  await b.close();
})();
