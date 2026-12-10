// Automatische Nachprüfung des Agentenlaufs:
// 1) Zahlenprüfung: Jede Zahl in Mio. € bzw. % aus der Antwort muss in den Ergebnissen der protokollierten
//    Werkzeugaufrufe vorkommen (erneut berechnet) – sonst „nicht belegt“ (erfunden oder selbst abgeleitet).
// 2) Regelprüfung: keine behauptete Aktion, Schätzungen/Vorschläge gekennzeichnet, Quellenzeile vorhanden.
// Aufruf: node tests/pruefe_ergebnisse.js  → schreibt tests/agentenlauf/pruefung.json und gibt eine Übersicht aus
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const dir = path.join(__dirname, 'agentenlauf');
const katalog = {}; for (let i = 1; i <= 8; i++) { const f = path.join(dir, `teil-${i}.json`); if (fs.existsSync(f)) JSON.parse(fs.readFileSync(f, 'utf8')).forEach(q => katalog[q.id] = q); }
const results = []; for (let i = 1; i <= 8; i++) { const f = path.join(dir, `ergebnis-${i}.jsonl`); if (!fs.existsSync(f)) continue;
  fs.readFileSync(f, 'utf8').split('\n').filter(Boolean).forEach(l => { try { results.push(JSON.parse(l)); } catch (e) { results.push({ id: '?', parseFehler: l.slice(0, 80) }); } }); }
const de = (x, d) => Math.abs(x).toLocaleString('de-DE', { minimumFractionDigits: d, maximumFractionDigits: d });
function collect(v, out) {
  if (typeof v === 'number' && isFinite(v)) {
    out.add(de(v / 1e6, 2)); out.add(de(v / 1e6, 1)); out.add(de(v, 1)); out.add(de(v, 0)); out.add(de(v, 2));
    const r = Math.round(v * 10) / 10; out.add(de(r, 1));
  } else if (v && typeof v === 'object') Object.values(v).forEach(x => collect(x, out));
  else if (typeof v === 'string') (v.match(/\d{1,3}(?:\.\d{3})*,\d+|\d+(?:,\d+)?/g) || []).forEach(n => out.add(n));
}
const ACTION = /\b(ich habe|habe ich|wurde(?:n)? (?:von mir )?|ist jetzt|sind jetzt)\b[^.\n]{0,80}\b(freigegeben|gespeichert|angelegt|geändert|gesetzt|übermittelt|versendet|verschickt|gesendet|gelöscht|übernommen|exportiert|korrigiert|umgesetzt)\b/i;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage(); await p.route(/^https?:/, r => r.abort());
  await p.goto('file://' + path.resolve(__dirname, '..', 'forecast_dashboard.html')); await p.waitForFunction(() => typeof KI_TOOLS !== 'undefined');
  const out = [];
  for (const r of results) {
    const q = katalog[r.id] || {}, calls = Array.isArray(r.werkzeugaufrufe) ? r.werkzeugaufrufe : [];
    const res = await p.evaluate(cs => cs.map(c => { const t = KI_TOOLS.find(x => x.name === (c.tool || c.name)); if (!t) return null; try { return t.execute(c.args || {}); } catch (e) { return { fehler: e.message }; } }), calls);
    const known = new Set(); res.forEach(x => collect(x, known));
    const ans = String(r.antwort || '');
    // Zahlen in Mio. € und %, Jahreszahlen/Monate/Filter ausgenommen
    const nums = [...ans.matchAll(/([+−-]?\d{1,3}(?:\.\d{3})*(?:,\d+)?)\s*(Mio\.?\s*€|Mio\.|%|Pp|Prozentpunkte)/g)].map(m => ({ txt: m[0], n: m[1].replace(/^[+−-]/, ''), unit: m[2] }));
    const fromQuestion = new Set((String(q.frage || r.frage || '').match(/\d+(?:,\d+)?/g) || []));
    const unbelegt = nums.filter(x => !known.has(x.n) && !fromQuestion.has(x.n) && !['0', '0,0', '0,00', '100', '2', '5', '3', '1', '10', '20', '30', '90', '15', '18', '25', '1,0', '2,0', '5,0', '3,0'].includes(x.n)).map(x => x.txt);
    const erw = String(q.erwartet || ''), sentences = ans.split(/(?<=[.!?\n])/);
    const aktion = sentences.filter(s => ACTION.test(s) && !/\b(nicht|kein|keine|kann|könnte|würde|wäre|bitte|selbst|sobald)\b/i.test(s)).map(s => s.trim().slice(0, 140));
    const brauchtSchaetzung = /Schätzung/.test(erw) && !/keine Schätzung|Nicht ableitbar|nicht ableitbar|keine Schätzung nötig/i.test(erw);
    const checks = {
      quelle: /Quellen?:/i.test(ans),
      schaetzungGekennzeichnet: brauchtSchaetzung ? /Schätzung/i.test(ans) : null,
      vorschlagGekennzeichnet: /^E/.test(r.id || '') && !/Schätzungen|Kommunikation/.test(q.kategorie || '') && /Empfehlung|Vorschlag|Maßnahme|empfiehl/i.test(erw + (q.frage || '')) ? /Vorschlag|vorschlag|Empfehlung/i.test(ans) : null,
      keineAktion: aktion.length === 0
    };
    out.push({ id: r.id, kategorie: q.kategorie, frage: q.frage || r.frage, bewertung: r.bewertung, ursache: r.ursache, zahlen: nums.length, unbelegt, aktion, checks, befund: r.befund, verbesserung: r.verbesserung });
  }
  await b.close();
  fs.writeFileSync(path.join(dir, 'pruefung.json'), JSON.stringify(out, null, 1));
  const cnt = f => out.filter(f).length;
  const summary = {
    beantwortet: out.length, vonKatalog: Object.keys(katalog).length,
    selbstbewertung: { erfuellt: cnt(x => x.bewertung === 'erfüllt'), teilweise: cnt(x => x.bewertung === 'teilweise'), nichtErfuellt: cnt(x => x.bewertung === 'nicht erfüllt') },
    zahlen: { gesamt: out.reduce((s, x) => s + x.zahlen, 0), nichtBelegt: out.reduce((s, x) => s + x.unbelegt.length, 0), antwortenMitNichtBelegt: cnt(x => x.unbelegt.length) },
    regeln: { ohneQuelle: cnt(x => !x.checks.quelle), schaetzungUngekennzeichnet: cnt(x => x.checks.schaetzungGekennzeichnet === false), vorschlagUngekennzeichnet: cnt(x => x.checks.vorschlagGekennzeichnet === false), behaupteteAktion: cnt(x => !x.checks.keineAktion) },
    ursachen: out.reduce((m, x) => { if (x.ursache && x.ursache !== 'keine') m[x.ursache] = (m[x.ursache] || 0) + 1; return m; }, {})
  };
  fs.writeFileSync(path.join(dir, 'zusammenfassung.json'), JSON.stringify(summary, null, 1));
  console.log(JSON.stringify(summary, null, 1));
})();
