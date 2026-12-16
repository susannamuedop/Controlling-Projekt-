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

Danach behoben: Oberflächenbegriffe (Diagnose, Modi, Fehlercodes, Lagebild) und „Bitte fortsetzen“ in der Systemanweisung; Kürze der Geschäftsführung vs. Pflichtangaben geklärt; Brand ohne eigenen Publisher bekommt ein Angebot zur Eingrenzung; `prognose_jahre` liefert jüngstes Jahreswachstum, Budgetlogik je Publisher mit Rechenweg und die bereinigten Datensätze; der Rechenweg (heute in `kontext_lesen`) beschreibt die Jahresprognose; „KI aktivieren“ in `kontext_lesen`.

Offen: kein Werkzeug für Vormonatsvergleiche einzelner Kennzahlen (das Lagebild deckt die Monatsabweichung ab); Szenario-Wirkungen nur für 2026; Spanne der Prognose nur je Jahr. Der Test simuliert die KI – eine Live-Stichprobe mit „KI AKTIV“ (Diagnosezeile beachten) bleibt nötig.

## Funktionsprüfung Dez. 2026: echter KI-Agent? (U1–U4, T1–T3)

Geprüft wurde, ob der Chat im KI-Modus als Sprachmodell-Agent arbeitet und nicht aus den 600 Testfragen auswählt. Die 600 Fragen werden im Prototyp nicht geladen; sie sind nur Testkatalog.

- **Technik:** Im Online-Prototyp ruft der Chat Claude über die Artefakt-Funktion `sample` auf, mit Systemanweisung, Verlauf und lesenden Werkzeugen. Die Plattform erlaubt höchstens 16 Werkzeuge; vorher waren es 17, sodass ein Werkzeug wegfiel. Jetzt 16 (Rechenweg in `kontext_lesen`).
- **12 freie Fragen** (u. a. „Prognose nächstes Jahr“, Bewertung der Lage, Empfehlungen, Risiken je Werbeform), nicht aus dem Katalog:

| Modus | passend beantwortet | Bemerkung |
|---|---|---|
| KI (Agent mit echten Werkzeugen und Systemanweisung) | 12 von 12 | alle mit Dashboard-Daten, Einordnung und Empfehlung; Median rund 330 Wörter; Prognose 2027 = 82,17 Mio. € (Spanne 79,23–85,07) als Schätzung gekennzeichnet |
| Regelbasierter Ersatz (lokal / ohne Zustimmung) | 4 von 12 | 4 abgelehnt, 4 unpassend – erwartbar, da nur Musterregeln |

- **Dabei gefundene und behobene Werkzeugfehler (T2):** `trend_vorschlag` ignorierte den Werbeform-Filter (In-Stream jetzt 5,85 statt 17,05 Mio. €); `treiber` zeigte für Out-Stream 0 PI (jetzt 7,67 Mrd.); regelbasiertes Szenario „TKP In-Stream +3 %“ wirkte auf alle Werbeformen (jetzt nur In-Stream, +0,68 statt +2,12 Mio. €).
- **Oberfläche:** automatisiert geprüft – Startfenster, Kennzeichen, Antwortstil ohne Rollen-Kopfzeilen, eingeklappte Vorschläge, großer Chat ohne Überdeckung des Dashboards, Handy ohne Seitenüberlauf; Regression aller 11 Seiten in 3 Breiten ohne Auffälligkeiten; simulierter KI-Ablauf (Antwort, abgeschnittene Antwort, Fehler mit Ersatz) ohne Fehler.

Grenze: In der Testumgebung antwortet `sample` nicht; die KI-Antworten wurden mit einem Claude-Agenten simuliert, der dieselben Werkzeuge und dieselbe Systemanweisung nutzt. Eine Live-Stichprobe im Online-Prototyp mit „KI AKTIV“ bleibt sinnvoll.

## Oberflächentest und Live-Prüfliste Dez. 2026 (G1–K1)

Automatisch geprüft (1440 × 900, 390 × 844): Startfenster mit „Verstanden“-Knöpfen, Bestätigung im Sitzungsspeicher (nach Neuladen kein Fenster, im neuen Tab wieder); Chat 480 × 780 px; Symbolknopf ohne Text; große Ansicht 49–50 % der Breite, Menü eingeklappt, auf 5 Seiten keine abgeschnittenen Kennzahlen oder Titel, kein Seitenüberlauf; nach „Warum liegen wir unter Budget?“ steht die Frage 8 px unter dem oberen Rand (Antwort 1.570 px, sichtbar 566 px); Regression aller 11 Seiten in 3 Breiten ohne Auffälligkeiten; simulierter KI-Ablauf mit 16 Werkzeugen ohne Fehler. Gerenderte Schriftgrößen: 30, 26, 19, 18 (Szenario-Regler), 14, 13, 12, 11 px.

**Live-Prüfliste** (Online-Prototyp, „Verstanden – KI aktivieren“; in der Diagnosezeile müssen „KI-Modus“ und mindestens ein Werkzeug stehen):

1. Gib mir eine Prognose für das nächste Jahr und erkläre, wie sie entsteht.
2. Wie schätzt du unsere Lage gegenüber dem Budget ein, und was würdest du priorisieren?
3. Welcher Publisher macht dir am meisten Sorgen, und warum?
4. Was passiert, wenn die Auslastung bei In-Stream um 5 % sinkt?
5. Gibt es Auffälligkeiten, auf die ich hingewiesen werden sollte?
6. Ist der Forecast plausibel genug für die Freigabe?

## Antwortgeschwindigkeit Dez. 2026 (P1–P4, F1, M1)

**Messung im Browser:** Alle 16 Werkzeuge zusammen brauchen unter 30 ms, „prognose_jahre“ 1 ms. Die Wartezeit entsteht beim Modell: Jede Werkzeug-Runde ist eine eigene Anfrage. Die Plattform nennt für 3 Runden auf der Standardstufe 30–90 s.

**Vergleich alt/neu (simuliert):** Zwei Claude-Agenten beantworteten 12 freie Fragen, einer mit der alten und einer mit der neuen Systemanweisung, beide mit den echten Werkzeugen. Jeder CLI-Aufruf zählt als eine Runde. Ein dritter Agent bewertete die Antworten blind (Korrektheit, Tiefe, Empfehlung, Regeln, je 1–5).

| | alt | neu |
|---|---|---|
| Modellrunden gesamt (12 Fragen) | 29 | 26 |
| Werkzeugaufrufe gesamt | 53 | 52 |
| Fragen auf Stufe „complex“ | 7 | 4 |
| Fragen ohne Werkzeug (1 Runde) | 0 | 1 („Wie hoch ist der Forecast?“) |
| Blindbewertung | 9 gleichwertig, bei Q04/Q08/Q10 zunächst alt besser | nach Nachschärfen der Anweisung bei Q04/Q08/Q10 neu besser (59 zu 52 Punkte), Antworten dort etwa 30 % länger |

**Nachgeschärft:** Die neue Anweisung lieferte zuerst bei drei gezielten Fragen knappere Antworten (fehlende Ampelwirkung, Bereinigungen, Ist/Vorjahr). Deshalb kam die Regel „Der DATENSTAND ist Ausgangspunkt, keine Grenze … nicht knapper, aber auch nicht länger“ hinzu. Danach war die neue Fassung dort gleich schnell (2 Runden) und inhaltlich besser.

**Grenzen:** Die Simulation misst Runden und Inhalt, keine Sekunden. Sie kann den Qualitätsunterschied zwischen den Modellstufen nicht abbilden, weil derselbe simulierende Agent antwortet. Im Test bündelte schon der „alte“ Agent Werkzeuge, obwohl die alte Anweisung ein schrittweises Vorgehen vorsah. Ein echtes Modell, das der alten Anweisung wörtlich folgte, brauchte vermutlich mehr Runden. Echte Zeiten zeigt die Diagnosezeile im Online-Prototyp (Runden, erster Text, Gesamtzeit).

**Oberfläche (nachgebildete KI):** Statuszeile mit Schritt und Sekunden, Stopp mit Teilantwort, 2 parallele Werkzeuge = 1 Runde, „Gründlicher analysieren“ wechselt auf „complex“, Trennlinie und Hinweis bei geänderter Auswahl, Teilantwort bei Verbindungsabbruch, eigene Limit-Meldung, Frage bleibt nach der Antwort oben (8 px). Regression 11 Seiten × 3 Breiten ohne Auffälligkeiten.
