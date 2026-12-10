# Testbericht KI-Chat (Dez. 2026)

## Vorgehen
- **Testkatalog:** 600 Fragen – Teil 1 (Q001–Q300: Analyse, Rückfragen, Grenzfälle) und Teil 2 (E001–E300: Empfehlungen, Vorschläge, Schätzungen), je mit erwartetem Verhalten (`chat_testkatalog*.csv/.md`).
- **Agentenlauf:** 8 Agenten haben den KI-Assistenten mit genau den Werkzeugen (`ki_tools_cli.js`) und der Systemanweisung (`agentenlauf/systemanweisung.txt`) nachgespielt, alle 600 Fragen beantwortet und streng bewertet (`agentenlauf/ergebnis-*.jsonl`).
- **Automatische Nachprüfung** (`pruefe_ergebnisse.js`): rechnet jeden protokollierten Werkzeugaufruf erneut und prüft, ob jede Zahl (Mio. €, %) in den Werkzeugergebnissen steht; prüft außerdem Quellenzeile, Kennzeichnung von Schätzungen/Vorschlägen und behauptete Aktionen.
- **Nachtest:** Nach den Verbesserungen wurden alle 131 Fragen mit Befund (plus Vorgänger in Gesprächsketten) erneut geprüft (`agentenlauf/nachtest-ergebnis-*.jsonl`).

## Ergebnis
| | Erfüllt | Teilweise | Nicht erfüllt |
|---|---|---|---|
| Erster Lauf (600 Fragen) | 549 | 49 | 2 |
| Nachtest (131 Fragen mit Befund) | 126 | 5 | 0 |
| **Gesamtstand** | **595** | **5** | **0** |

Die Bewertung stammt von den Agenten selbst (eher wohlwollend); die harte Prüfung erfolgt über die automatische Nachprüfung:
- **Zahlen:** 5.375 Zahlen in Antworten. Nicht wörtlich in Werkzeugergebnissen: 617 – davon stehen 261 Antworten mit sichtbarem Rechenweg (Summen, Differenzen) oder zitieren Datenqualitäts-Texte; 29 Antworten ohne sichtbaren Rechenweg (meist abgeleitete Prozentwerte). Kein Hinweis auf erfundene Zahlen.
- **Regeln:** Quellenzeile in allen Antworten; Schätzungen immer gekennzeichnet; keine ausgeführte oder behauptete Aktion (einziger Treffer: „Ich habe nichts versendet.“); 8 Empfehlungen ohne Kennzeichnung „Vorschlag“ im ersten Lauf → Regel verschärft.

## Verbesserungen aus den Befunden
- **Datenqualität:** Abweichungszerlegung ohne Datensätze mit fehlenden/unplausiblen Werten, eigener „Datenqualitätseffekt“ (Gamma In-Page Dezember ohne TKP, Beta In-Stream November mit Auslastung > 100 %); Hinweise mit Betrag in allen Werkzeugen; bereinigte Treiberwerte. Wirkt auch im regelbasierten Chat (Gamma wird nicht mehr als Reichweitenproblem gedeutet).
- **Szenarien:** standardmäßig nur offene Monate; unplausible Datensätze bleiben unverändert; Pauschalerlöse; GuV je Publisher; hypothetische Provisionssätze, weitere Kosten und Typ (ohne Änderung der Konfiguration).
- **Neue Werkzeuge/Felder:** Zielwertsuche (Budget, grüne/gelbe Schwelle, Puffer bis Rot, Warnung bei unrealistischen Werten), Versionsvergleich, Quartal und Publisher × Werbeform, bereinigte Gesellschaftssicht, Ampel als Farbe mit Schwellen in €, Erreichungsgrad zum Jahresbudget, Trend je Monat, Sondereffekte Vorjahr in €, Übergabefelder und Freigaberegeln.
- **Systemanweisung:** Prämissen prüfen, Einschätzungen kennzeichnen, Negativszenarien direkt rechnen, keine erledigten Schritte in Entwürfen, „Worst Case“ definiert, eigener Publisher aus dem Filter, Planjahr-Regel, Ampelbegriffe.
- **Katalog:** Folgefragen als Rückfragen verknüpft, Erwartungen an den Datenstand angepasst (z. B. Ampel bereits gelb).

## Offene Punkte
- **E102:** Ein niedrigerer TKP nur auf zusätzlich verkauftes Inventar ist mit der Szenario-Rechnung nicht abbildbar (sie ändert den TKP aller betroffenen Datensätze).
- Der Test spielt die KI mit Agenten nach; die echte KI im Online-Prototyp nutzt dieselben Werkzeuge und Regeln, sollte aber stichprobenartig im Browser geprüft werden (Katalog als Leitfaden).
