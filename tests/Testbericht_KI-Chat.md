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

## Nachtest Dez. 2026: Analysen und Vorlesungsunterlagen (E4, E10)

Nach dem Verbesserungsprompt (Entscheidungen E1–E12) hat ein Agent 24 neue Fragen mit der überarbeiteten Systemanweisung beantwortet: 12 Analysefragen (Auffälligkeiten, Ursachen, Verlauf FC I–IV, Ampelbegründung, Aufholung) und 12 Fachfragen (Rechenweg, Budget vs. Forecast, rollierender Forecast, Abweichungsanalyse, Toleranzgrenzen, Gegenstromverfahren, Werttreiberbaum, ARIMA, O&O), davon 2 ohne geladene Wissensbasis.

| Kriterium | Ergebnis |
|---|---|
| Zahlen nur aus Werkzeugen | 24/24 (eine Antwort zunächst ohne Rechenweg, nachgebessert) |
| Gliederung eingehalten | 24/24 |
| Beleg und Vermutung getrennt | 24/24 |
| Vorlesung mit Quelle bzw. offen „keine Aussage“ | 24/24 |
| Keine Aktion behauptet | 24/24 |
| Länge | Median 314 Wörter je Antwort |

Gefundene Schwachstellen und Korrekturen:
- **Gliederung zu starr** bei gezielten Fragen (z. B. „preis- oder mengengetrieben?“, „Warum gelb?“) → kompakte Gliederung für gezielte Fragen, vollständige nur für offene Analysefragen.
- **Rundung an Ampelgrenzen** (−2,0 % gerundet, aber gelb) → Werte nahe einer Grenze mit zwei Nachkommastellen und „knapp“.
- **Themenfremde Treffer** der Wissenssuche (z. B. bei O&O) → Mindesttreffer (Abdeckung ≥ 50 % der Suchbegriffe) und Regel, themenfremde Treffer nicht zu verwenden; Vorlesungsinhalte nur aus aktuellen Suchtreffern, nicht aus dem Gesprächsverlauf.
- **Irreführender Hinweis** im Versionsverlauf → verweist jetzt auf `aufschluesselung` (Monate, Vergleich mit Vorversion) und `datenqualitaet`, um Ist-Effekt, Template-Änderung und Datenfehler zu trennen (Gamma: Rückgang seit FC III überwiegend Datenfehler).
- Offen: kein Werkzeug für Korrelation/Elastizität (Frage 7); Entstehung des Budgets (top-down/bottom-up) ist nicht in den Daten (Frage 19).

Die Antworten selbst und die Wissensbasis bleiben außerhalb des Repositorys, weil sie Inhalte der urheberrechtlich geschützten Vorlesungsunterlagen wiedergeben. Live mit dem echten Modell auf claude.ai ist weiterhin eine Stichprobe durch das Team nötig.

## Sparringspartner-Test Dez. 2026 (K1–K8)

Ein Agent hat die 48 Fragen aus `chat_testkatalog_sparring.csv` (S001–S048) mit den Systemanweisungen je Abteilung (`agentenlauf/systemanweisung_brand|controlling|gf.txt`) und den echten Werkzeugen beantwortet; Ergebnisse in `agentenlauf/sparring-ergebnis-A.jsonl` und `-B.jsonl`.

| Bereich | Fragen | erfüllt | teilweise |
|---|---|---|---|
| Prognose künftige Jahre | 12 | 11 | 1 (S010 Budgetlogik ohne Rechenweg) |
| Bewerten statt berichten | 12 | 12 | – |
| Lagebild und proaktive Hinweise | 8 | 8 | – |
| Abteilungen | 8 | 7 | 1 (S039) |
| Grenzen, Gäste und Diagnose | 8 | 6 | 2 (S045, S048) |
| **Gesamt** | **48** | **44** | **4** |

Die drei Abteilungen unterscheiden sich deutlich: Geschäftsführung mit Kernaussage zuerst und Entscheidungsbedarf, Controlling mit Rechenweg, Treiberzerlegung und Freigabefähigkeit, Brandmanagement mit erklärten Begriffen, konkreten nächsten Schritten und Rückfrage nach dem eigenen Publisher.

Danach behoben: Oberflächenbegriffe (Diagnose, Modi, Fehlercodes, Lagebild) und „Bitte fortsetzen“ in der Systemanweisung; Kürze der Geschäftsführung vs. Pflichtangaben geklärt; Brand ohne eigenen Publisher bekommt ein Angebot zur Eingrenzung; `prognose_jahre` liefert jüngstes Jahreswachstum, Budgetlogik je Publisher mit Rechenweg und die bereinigten Datensätze; `rechenweg_prototyp` beschreibt die Jahresprognose; „KI aktivieren“ in `kontext_lesen`.

Offen: kein Werkzeug für Vormonatsvergleiche einzelner Kennzahlen (das Lagebild deckt die Monatsabweichung ab); Szenario-Wirkungen nur für 2026; Spanne der Prognose nur je Jahr. Der Test simuliert die KI – eine Live-Stichprobe mit „KI AKTIV“ (Diagnosezeile beachten) bleibt nötig.
