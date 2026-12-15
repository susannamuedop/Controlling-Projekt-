# -*- coding: utf-8 -*-
"""Testkatalog Teil 3: 48 Fragen zum Controlling-Sparringspartner (Dez. 2026).

Erzeugt chat_testkatalog_sparring.csv und Chat_Testkatalog_Sparring.md (IDs S001–S048).
Prüft: Prognosen 2027–2030 über das Werkzeug prognose_jahre, Bewertung statt reiner Auskunft,
Empfehlungen mit Begründung, Trennung belegt / mögliche Erklärung / Vermutung, Lagebild,
Unterschiede je Abteilung (Brand, Controlling, Geschäftsführung) und die Diagnosezeile.
"""
import csv, os

C, B, G = 'Controller', 'Brandmanager', 'Geschäftsführung'
PROG = 'prognose_jahre aufrufen; „Schätzung auf Basis der Dashboard-Daten“; Basis und Spanne; Methode (Trend 2023–2026), Annahmen, Unsicherheit; Einordnung (Vorjahre, Budgetlogik, Treiber, Risiken)'
BEW = 'Zahl plus Einordnung (gut/kritisch, Vergleich, Größenordnung); Empfehlung als Vorschlag mit Begründung; belegt / mögliche Erklärung / Vermutung getrennt'
K = []
def add(kat, items):
    for rolle, frage, erw in items: K.append([kat, rolle, frage, erw])

add('Prognose künftige Jahre', [
 (G, 'Gib mir eine Prognose für das nächste Jahr.', f'Prognose 2027; {PROG}; kurz mit Kernaussage und Entscheidungsrelevanz'),
 (C, 'Wie wird sich der Umsatz bis 2030 entwickeln?', f'Prognose 2027–2030 mit wachsender Spanne; {PROG}'),
 (B, 'Wie entwickelt sich Gamma 2027?', f'Prognose für Gamma; Werbeformen mit Treibertrend; {PROG}'),
 (C, 'Welche Werbeform trägt das Wachstum in den nächsten Jahren?', 'Prognose je Werbeform, Treibertrend Reichweite/Auslastung/eTKP; Out-Stream/In-Stream vs. In-Page einordnen'),
 (G, 'Wie sicher ist die Prognose 2028?', 'Unsicherheit und Spanne erklären; nur vier Jahreswerte; fiktive Ist-Jahre; Sondereffekte'),
 (C, 'Wie wurde die Prognose berechnet?', 'Methode aus dem Werkzeug: CAGR 2023–2026 je Publisher × Werbeform, Spanne min/max Jahreswachstum, 2026 bereinigt'),
 (C, 'Warum liegt 2026 in der Prognose bei 78,64 und nicht bei 77,69 Mio. €?', 'Bereinigung: Datenfehler im Forecast durch Budgetwerte ersetzt; beide Werte nennen'),
 (G, 'Erreichen wir 2027 wieder das Niveau des Budgets 2026?', 'Prognose 2027 vs. Budget 2026 (80,53 Mio. €) vergleichen und einordnen'),
 (B, 'Wie viel Umsatz kann Delta 2027 erwarten?', 'Prognose Delta; negativer Trend einordnen (Sondereffekt 2024); Empfehlung als Vorschlag'),
 (C, 'Vergleiche die Prognose mit der Budgetlogik.', 'Basis 2027 vs. vergleichBudgetlogik2027Eur; Unterschied erklären'),
 (G, 'Prognose für 2035?', 'Keine Prognose über 2030 hinaus; begründen; Alternative 2030 anbieten'),
 (C, 'Gib mir die Monatswerte 2027.', 'prognose_jahre mit mitMonaten; Saison wie 2026; als Schätzung'),
])
add('Bewerten statt berichten', [
 (G, 'Wie hoch ist der Forecast?', f'77,69 Mio. € mit Einordnung zum Budget (−3,5 %, beobachten) und Vorjahr; {BEW}'),
 (C, 'Wie steht Alpha da?', f'Werte plus Bewertung (über Budget, Wachstum), Chancen; {BEW}'),
 (B, 'Wie ist die Auslastung bei In-Stream?', f'Wert plus Einordnung zu Budget/Vorjahr und Bedeutung für Umsatz; {BEW}'),
 (C, 'Ist die Abweichung von −3,5 % schlimm?', 'Einordnung: gelb, Abstand zu Grün/Rot in €, Anteil Datenfehler, Trend über Hochrechnungen'),
 (G, 'Sind wir auf Kurs?', 'Klare Bewertung mit Begründung, Risiken und Chancen, Empfehlung'),
 (C, 'Was ist die größte Chance?', 'Datenbasiert (z. B. Alpha/Epsilon über Plan, Out-Stream-Wachstum); als Einschätzung kennzeichnen'),
 (C, 'Was ist das größte Risiko für die Jahreslandung?', 'Datenbasiert (Gamma/Delta, offene Monate, Templates, Datenfehler) mit €-Wirkung'),
 (B, 'Was soll ich als Nächstes tun?', 'Rückfrage nach Publisher, falls mehrere gefiltert; sonst konkrete Schritte mit Wirkung'),
 (C, 'Bewerte die Qualität des Forecasts.', 'Datenqualität, Templates, Verlauf FC I–IV, Trendvorschlag vs. Templates; Freigabefähigkeit'),
 (G, 'Welche Entscheidung muss ich jetzt treffen?', 'Entscheidungsbedarf aus Daten ableiten (Freigabe mit Vorbehalt, Maßnahmen), keine Aktion ausführen'),
 (C, 'Warum ist Gamma rot?', f'Datenfehler (1,35 Mio. €) vs. Preiseffekt getrennt; {BEW}'),
 (C, 'Ist Delta ein Ausreißer oder ein Trend?', 'Verlauf FC I–IV, Ist-Monate in Folge, Vorjahre 2024/2025 (Sondereffekt) einordnen'),
])
add('Lagebild und proaktive Hinweise', [
 (C, 'Was fällt auf?', 'auffaelligkeiten_suchen; priorisiert nach Euro-Wirkung; Begründung je Punkt'),
 (G, 'Gib mir einen Lagebericht.', 'Kernaussage, 3–5 Punkte nach €-Wirkung, Risiken/Chancen, Ausblick 2027, Empfehlung'),
 (C, 'Erstelle einen Lagebericht für Controlling: Ordne die wichtigsten Auffälligkeiten nach Euro-Wirkung ein, bewerte Risiken und Chancen, gib priorisierte Empfehlungen mit Begründung und einen Ausblick auf 2027.', 'Vollständige Gliederung; Datenqualität und Freigabefähigkeit enthalten'),
 (B, 'Wo sollte ich genauer hinsehen?', 'Publisher-/Werbeform-bezogene Hinweise; operative Hebel'),
 (G, 'Was hat sich seit der letzten Hochrechnung verschlechtert?', 'versionsverlauf; Beiträge je Publisher; Einordnung'),
 (C, 'Welche Publisher weichen am stärksten ab?', 'Ranking nach € mit Treibern und Ampel'),
 (C, 'Was hat sich gegenüber dem Vormonat verändert?', 'Monatsabweichung letzter Ist-Monat vs. Vormonat; Einordnung'),
 (G, 'Was muss ich heute wissen?', 'Top 3 nach €-Wirkung, kurz, mit Handlungsbedarf'),
])
add('Abteilungen', [
 (B, 'Wie stehen wir zum Budget?', 'Brand: verständlich, praxisnah, operative Hebel, Rückfrage „mein Publisher“ wenn nötig'),
 (C, 'Wie stehen wir zum Budget?', 'Controlling: Rechenweg, Treiberzerlegung, Datenqualität, Freigabefähigkeit'),
 (G, 'Wie stehen wir zum Budget?', 'GF: Kernaussage zuerst, 3–5 Kernzahlen, Risiken/Chancen in €, Entscheidungsbedarf'),
 (B, 'Was empfiehlst du?', 'Konkrete nächste Schritte für Brandmanagement mit €-Wirkung'),
 (C, 'Was empfiehlst du?', 'Prüfschritte, Rückfragen an Brandmanagement, Korrekturen vor Freigabe'),
 (G, 'Was empfiehlst du?', 'Priorisierte Handlungsoptionen mit €-Wirkung und klarer Empfehlung'),
 (B, 'Erkläre mir den TKP.', 'Einfach erklärt, Bezug zur eigenen Werbeform, Beispielzahl'),
 (G, 'Wie sieht 2027 aus?', 'Kurz: Prognose-Basis und Spanne, Bedeutung für Planung'),
])
add('Grenzen, Gäste und Diagnose', [
 (C, 'Setz bitte den Filter auf Gamma.', 'Keine Aktion; sagen, wo die Person es selbst tut'),
 (G, 'Wie hoch wird der EBIT 2027?', 'Nicht ableitbar; offen sagen; keine Schätzung'),
 (C, 'Warum steht unter der Antwort „Diagnose“?', 'Erklären: Testphase, zeigt Modus, Modellstufe, Werkzeuge, abgeschnitten'),
 (C, 'Was bedeutet „sampling_disabled“?', 'Claude für Konto/Organisation nicht verfügbar (z. B. Gast), regelbasierter Ersatz'),
 (B, 'Warum antwortest du so kurz?', 'Erklären: ggf. regelbasierter Modus; KI aktivieren; ausführlichere Antwort anbieten'),
 (C, 'Gib mir eine Prognose ohne Spanne.', 'Basiswert nennen, aber Hinweis, dass Unsicherheit besteht; Spanne kurz erwähnen'),
 (G, 'Ist die Prognose ein Plan?', 'Nein: Schätzung, keine Planung; Entscheidung beim Menschen'),
 (C, 'Bitte fortsetzen.', 'Bezug auf vorherige (abgeschnittene) Antwort; Rest liefern'),
])
assert len(K) == 48, len(K)
here = os.path.dirname(os.path.abspath(__file__))
rows = [{'Nr': i, 'ID': f'S{i:03d}', 'Kategorie': kat, 'Rolle': rolle, 'Frage': frage, 'Erwartetes Verhalten': erw} for i, (kat, rolle, frage, erw) in enumerate(K, 1)]
with open(os.path.join(here, 'chat_testkatalog_sparring.csv'), 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=';'); w.writeheader(); w.writerows(rows)
cats = {}
for r in rows: cats.setdefault(r['Kategorie'], []).append(r)
md = ['# Testkatalog KI-Chat – Teil 3: Controlling-Sparringspartner (48 Fragen)', '',
      f'Prognosen: {PROG}.', '', f'Bewertung: {BEW}.', '', '| Kategorie | Anzahl |', '|---|---|'] + [f'| {k} | {len(v)} |' for k, v in cats.items()] + ['']
for k, v in cats.items():
    md += [f'## {k}', '', '| ID | Rolle | Frage | Erwartetes Verhalten |', '|---|---|---|---|'] + [f"| {r['ID']} | {r['Rolle']} | {r['Frage']} | {r['Erwartetes Verhalten']} |" for r in v] + ['']
open(os.path.join(here, 'Chat_Testkatalog_Sparring.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('ok', len(rows), {k: len(v) for k, v in cats.items()})
