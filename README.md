# Umsatz-Forecast-Cockpit

Klickbarer Prototyp eines KI-gestützten Umsatz-Forecast-Dashboards für ein Controlling-Projekt (Medienvermarktung, digitale Werbeerlöse). Alle Daten sind fiktiv und anonymisiert.

## Dateien

| Datei | Inhalt |
|---|---|
| `forecast_dashboard.html` | Der Prototyp – eine einzige HTML-Datei, läuft ohne Backend direkt im Browser |
| `Dokumentation_Forecast-Dashboard.pdf` | Dokumentation: Analyse, Aufbau, Berechnungslogik, Annahmen, Grenzen |
| `Dokumentation_Forecast-Dashboard.html` | Dieselbe Dokumentation als Webseite |

## Starten

`forecast_dashboard.html` im Browser öffnen. Für den Import von `.xlsx`/`.xls` wird eine Internetverbindung benötigt (SheetJS wird von cdnjs geladen); CSV-Import funktioniert offline.

## Design

Dashboard und Dokumentation folgen dem RTL-Corporate-Design: Pink (`#E6007E`) als Akzentfarbe, neutrales Anthrazit für Navigation und Text, Schrift Inter (Ersatz für die nicht frei verfügbare Hausschrift). Die Farben sind zentral als CSS-Variablen (`--pink`, `--navy`, `--blue` …) und in den Chart-Paletten (`C`, `PUB_COLORS`, `GES_COLORS`, `IMPORT_PALETTE`) hinterlegt. Rot/Grün bleiben für Ampel und Abweichungen erhalten.

## Funktionen

- **Statusübersicht** für das Controlling: Ist-Erlöse, Forecast, Budget, Abweichung (€ und %), GuV-relevanter Betrag; Zahlenmatrix je Publisher, gruppiert nach intern/extern; Vorjahr per Schaltfläche einblendbar
- **Publisher-Differenzierung**: intern/extern und Owned & Operated, individueller Provisionssatz je Publisher
  - Netto 4 = Netto 2 − Provision (Ausschüttungsgröße)
  - GuV-relevant intern = Netto 4 + Provision · extern = Provision − weitere Kosten
- **Konfiguration**: Typ, Provisionssatz, weitere Kosten, Ausnahmen, SAP-Zuordnung (Konto, Kostenart, Kostenstelle); Änderungen rechnen sofort alles neu. Provisionssätze sind mit einer Empfehlung vorbelegt (intern 15–18 %, extern 25–30 %), weitere Kosten extern vorläufig mit 5 % (Skonto 2 % + Agenturkosten 3 %); beides ist markiert und anpassbar
- **Publisher-Vergleich**: intern vs. extern, O&O vs. übrige, zwei Publisher
- **Datenquellen**: Power BI (Ist, Vorjahr, Vormonat), Publisher-Systeme, Publisher-Excel – Übernahme und tägliche Aktualisierung simuliert
- Forecast-Analyse, Szenarien, Datenqualität, KI-Forecast-Vorschlag, Excel-Import mit Prüfung
- GuV-Überleitung und **Übergabe an die Finanzbuchhaltung** (Information, keine SAP-Buchung) nach Freigabe Brand → Controlling → Geschäftsführung
- **Template-Auswahl in der Navigation**: Publisher × Werbeform als Mehrfachauswahl, filtert das gesamte Dashboard
- Simulierter, regelbasierter Controlling-Chat mit drei Rollen
- Weitere Kennzahlen der bisherigen Übersicht im eigenen Menüpunkt

## Offene Konfigurationspunkte

Provisionssätze je Publisher, „weitere Kosten“ bei externen Publishern, die tatsächliche Zuordnung intern/extern/O&O und die SAP-Zuordnung sind in den Projektunterlagen nicht genannt. Provisionssätze sind mit einer **Empfehlung** vorbelegt (Alpha 15 %, Beta 15 %, Gamma 18 %, Delta 25 %, Epsilon 30 %), weitere Kosten extern **vorläufig** mit 5 %. Beides ist im Dashboard markiert und im Bereich „Konfiguration“ zu bestätigen oder anzupassen. Die bisherigen pauschalen Abzüge (Skonto, Agenturkosten, Provision 1,5 %, Partner-Ausschüttung 55 %) sind entfernt und bleiben offen; ebenso die SAP-Zuordnung.

## Bedienung

### Navigation und Template-Auswahl

Die linke Navigation enthält neben den Bereichen den Block **Templates** (Zähler „eingegangen / erwartet“, z. B. 17/20):

| Aktion | Wirkung |
|---|---|
| Klick auf eine Werbeform (z. B. „Gamma – In-Page“) | nimmt das Template in die Auswahl auf bzw. entfernt es wieder |
| Klick auf einen Publisher | wählt alle seine Werbeformen aus bzw. ab („–“ = Teilauswahl) |
| Pfeil ▶ | klappt die Werbeformen auf/zu, ohne die Auswahl zu ändern |
| „✕ aufheben“, Pill „n Templates ausgewählt ✕“ oder „Filter zurücksetzen“ | hebt die Auswahl auf |

Die Auswahl wirkt in der zentralen Datenabfrage (`rowsFor()`) und damit auf alle Kennzahlen, Diagramme, Tabellen, Datenqualität, GuV-Überleitung, Übergabe an die FiBu, Statusübersicht, Publisher-Vergleich, Szenarien, KI-Vorschlag und Chat. Der Publisher-Filter folgt der Auswahl. Statuspunkte je Template: grün = eingegangen und unauffällig, gelb = in Prüfung bzw. Auffälligkeiten, rot = ausstehend bzw. kritischer Fehler.

Die Schritte unter **Prozess** sind anklickbar und springen in den passenden Bereich (Datenqualität, Freigabe & Übergabe, GuV-Überleitung, Forecast-Analyse).

### Hinweise und Erklärungen

- Maus: Erklärungen erscheinen beim Überfahren (Diagrammwerte, Statuspills, Hinweis-Chips, Templates).
- Handy/Tablet: dieselben Erklärungen erscheinen beim Antippen; erneutes Tippen oder Tippen daneben schließt sie.
- „Hinweis(e)“ in der Ampelübersicht: Kurzliste beim Überfahren, Klick öffnet alle Hinweise mit Befund, Prüfregel und Empfehlung.

### Vorjahr einblenden

Die Schaltfläche **„+ Vorjahr einblenden“** steht oben rechts in jeder Übersicht (Statusübersicht, Publisher-Vergleich, Forecast-Analyse, Szenarien, GuV-Überleitung, Weitere Kennzahlen). Sie gilt seitenübergreifend und ist standardmäßig aus. Eingeblendet zeigen Kennzahlen „ggü. Vorjahr“, Diagramme das Vorjahr als zusätzlichen Balken bzw. gestrichelte Linie (auch Reichweite, TKP, Auslastung) und Tabellen die Spalten „Vorjahr“ und „ggü. VJ“ (in „Status je Publisher“: „IST 2025“ ganz links und „Abw. Forecast zu Vorjahr“).

**Vorjahresdaten (IST 2025, fiktiv):** aus dem Budget 2026 zurückgerechnet um das unterstellte Wachstum je Publisher und je Werbeform (Video wächst, Display stagniert, Out-Stream ausgebaut, Partner stabil), mit eigenem Saisonverlauf 2025 (schwächerer Jahresstart, tieferes Sommerloch), Sondereffekten (Beta: starke TV-Show im Q4 2025; Delta: kein Sport-Großereignis im Juni/Juli 2025) und Monatsschwankungen. Ergebnis Netto 2: Vorjahr 77,13 Mio. €, Budget +4,4 %, Forecast +0,7 %.

### Darstellung nach Controller-Feedback (Dez. 2026)

Abgestimmte Änderungen; Berechnungslogik und Kennzahlen bleiben unverändert.

| Punkt | Umsetzung |
|---|---|
| Kennzahlen-Kästen | 4 statt 6 Kästen: Ist · Forecast Gesamtjahr · Budget · GuV-relevant. Der Forecast-Kasten zeigt beide Vergleiche (zu Budget mit Ampel, zu Vorjahr), der separate Abweichungskasten entfällt (Punkt 7 nach Controller-Vorschlag). Ist-Kasten mit Abweichungsbetrag |
| Abweichungen benennen | Tabelle „Status je Publisher“: zweizeilige Überschriften „Abw. Ist zu Budget“, „Abw. Forecast zu Budget“, „Abw. Forecast zu Vorjahr“ mit „Mio. € \| %“ darunter |
| Ist vs. Budget (YTD) | Spaltenblock „Year-to-Date (YTD)“: Ist, Budget desselben Zeitraums, Abweichung; daneben Block „Gesamtjahr“ mit Forecast, Budget, Abweichung. Der YTD-Zeitraum läuft mit der Version mit (FC IV: Jan–Okt) |
| Zeiträume | Variante A: ein übergeordneter Hinweis „Zeiträume“ über den Kästen (Forecast, Budget, Vorjahr = Gesamtjahr; Ist = YTD) |
| Weitere Kosten | GuV-Überleitung: eigene Zeilen „Provision extern“, „− weitere Kosten extern“ (Satz je Publisher, vorläufig) und „= GuV extern“; offene Punkte (Kostenarten, Bezugsbasis, Quelle) gekennzeichnet |
| Vorjahr | Vorjahresspalte (IST 2025, Gesamtjahr) ganz links vor dem Ist |
| Zahlenformat | Beträge einheitlich in Mio. € mit 2 Nachkommastellen, kaufmännisch gerundet; in Tabellen steht die Einheit im Spaltenkopf; Prozente mit 1 Nachkommastelle; Hinweis „Rundungsdifferenzen möglich“. Detailtabellen (Datensatzebene, Import-Prüfung, Übergabedaten) zeigen genaue Euro-Beträge |

### Design und Vorjahr (Dez. 2026)

- **Design** nach Vorlage: minimalistisch, abgerundete Kästen, Hinweis „KI-Prototyp“ als Badge im Kopf und als Fußzeile; Kopfzeile zweizeilig (Version und Wertebene oben, Monat/Publisher/Gesellschaft darunter); Menü gegliedert in Analyse · Arbeiten · Hintergrund, Templates und „Prozess & Info“ einklappbar, „Menü einklappen“ für schmale Symbolleiste; „Auf dieser Seite“-Sprungleiste; Quellen als ⓘ-Hinweis an den Kennzahlen; Budget-Balken weiß mit schwarzem Rand.
- **Vorjahr IST 2025 (fiktiv)** auf zwei Wegen: als Version „IST 2025 (Vorjahr)“ im Versions-Filter (alle Bereiche zeigen dann 2025; Budget 2025 und IST 2024 liegen nicht vor, Vergleiche entfallen) und als Menüpunkt **„Vorjahreswerte“** (bis Dez. 2026: „Vorjahr 2025“) mit Abweichung Vorjahr (Δ AJ-VJ, Δ in %) je Monat, Publisher und Werbeform – wie die Abweichungsblöcke im Planungstemplate.
- **Abgleich mit dem Planungstemplate:** Perioden IST 2025, FC IV 2026, BUD 2027, Trend 2028–2030; sechs Werbeformen (In-Page, In-Stream, In-Stream Content-Roll, Out-Stream, Affiliate, YouTube). Der Prototyp bleibt bewusst bei vier Werbeformen und ohne Planjahre 2027 ff. (abgestimmt); Werte bleiben fiktiv und anonymisiert.

### Verbesserungen Dez. 2026 (Verbesserungsprompt, Entscheidungen E1–E12)

| Punkt | Umsetzung |
|---|---|
| E1 Frühwarnung | Hinweise „Verschlechterung“ (Forecast mehrmals in Folge gesunken, FC I → FC IV) und „Anhaltend“ (Ist-Monate in Folge unter Budget), nötige Aufholung der offenen Monate. Optionale Wesentlichkeitsgrenze in €: prozentual rote Abweichungen darunter werden gelb. Alle Grenzen sind **Annahmen** und in der Konfiguration („Ampel- und Frühwarn-Kriterien“) anpassbar; die Vorlesungsunterlagen enthalten keine Toleranzgrenzen für Umsatzabweichungen |
| E2 Ampel-Begründung | Jede Budget-Ampel (Kopfzeile, Ist-, Forecast-Kasten, Ampelübersicht) ist anklickbar: „Warum?“-Fenster mit Wert, Regel, Abstand zur nächsten Farbe, Treibern, Frühwarnung und Vorschlag |
| E3 Ein Wortschema | Grün = unauffällig, Gelb = beobachten, Rot = handeln – für Budget-Ampel, Datenqualität und Prüfung vor Übergabe. Widersprüche behoben (fehlendes Template überall rot, Zählung kritischer Punkte, Grenzfall −5 %), Ampel auch beim Ist YTD |
| E4 Vorlesungsunterlagen | Wissensbasis laden (nur Browser), Werkzeug `wissen_suchen`, Quellenangabe und Trennung von eigenen Schlussfolgerungen |
| E5 Owned & Operated | Erklärung am Etikett und in der Konfiguration: allgemeines Begriffsverständnis, Zuordnung fiktiv und nicht begründet, ohne Wirkung auf Berechnungen |
| E6 Layout | Leere Boxen auf „Weitere Kennzahlen“ (doppelte IDs), Ampel-Etikett außerhalb des Kastens, abgeschnittene Spalten (Vorjahr, Konfiguration), Handy-Überlauf (Szenarien, Template-Matrix) behoben; einheitliche Kontextleiste auf allen Seiten |
| E7 Farben | Intern Lila, extern Pink (auch Delta und Importpalette); Orange bleibt der Ampel „beobachten“ vorbehalten |
| E8 Stream/Page | Glossar und Hinweis: In-Stream → Video Views, In-Page und Out-Stream → Page Impressions (wie in der Planungsvorlage) |
| E9 Vorjahreswerte | Reiter umbenannt, Jahresauswahl (seit PR #11 mit fiktiven Werten 2023 und 2024, siehe unten) |
| E10 Chat-Analysen | Feste Antwortgliederung, neue Werkzeuge `auffaelligkeiten_suchen`, `versionsverlauf`, `rechenweg_prototyp` (seit PR #14 in `kontext_lesen`) |
| E11 Einklappen | Jede Box ein- und ausklappbar (Kennzahlen-Kästen bleiben sichtbar), Kurzwert in der Kopfzeile, „Alle ein/aus“ je Seite, Zustand im Browser gemerkt |
| E12 Power BI | Datenquellen: Weg „Power-BI-Export → Import“ mit erkannten Spalten; automatische Anbindung ausdrücklich als nicht umgesetzt und nicht geprüft markiert |

### Vorjahreswerte 2023–2025 (fiktiv, Dez. 2026)

- Neben IST 2025 gibt es jetzt **IST 2024** und **IST 2023** (fiktiv). Jedes Jahr ist aus dem Folgejahr zurückgerechnet – mit eigenem Wachstum je Publisher und Werbeform, eigenem Saisonverlauf, Sondereffekten und Monatsschwankungen (2024: Sport-Großereignis bei Delta im Juni/Juli, Nachrichtenlage bei Alpha im November; 2023: Relaunch Gamma im Frühjahr, starke Show bei Beta zu Jahresbeginn, Out-Stream noch im Aufbau).
- Netto 2 gesamt: IST 2023 69,79 · IST 2024 73,74 (+5,6 %) · IST 2025 77,13 (+4,6 %) · FC IV 2026 77,69 Mio. € (+0,7 %). IST 2025 und alle 2026er-Werte sind unverändert.
- Reiter „Vorjahreswerte“: Vergleichsjahr 2023 / 2024 / 2025 wählbar, Tabelle „Entwicklung 2023–2026“; die Jahre sind auch als Versionen „IST 2024“ und „IST 2023“ im Versions-Filter wählbar. Der KI-Chat vergleicht über `vorjahr_vergleich` mit `jahr`.
- Excel mit allen Werten: [`daten/Vorjahreswerte_fiktiv_2023-2026.xlsx`](daten/Vorjahreswerte_fiktiv_2023-2026.xlsx) – Blatt „Übersicht“ (Jahre × Publisher/Werbeform, Veränderungen, Monate; per Formel), „Daten“ (1.200 Zeilen: Reichweite, AI-Faktor, Auslastung, TKP, Netto 2 per Formel) und „Annahmen“. Struktur angelehnt an die Planungsvorlage, keine Werte daraus übernommen.

### KI-Chat als Controlling-Sparringspartner (Dez. 2026, Entscheidungen K1–K8)

| Punkt | Umsetzung |
|---|---|
| Ursache „keine Prognosen, kurze Antworten“ | Die beschriebenen Antworten stammten vom regelbasierten Ersatz-Assistenten (lokal geöffnet, ohne Zustimmung oder nach KI-Fehler). Die 600 Testfragen sind nur Testkatalog, keine Antwortquelle |
| K1 Diagnose | Unter jeder Antwort (Testphase): Modus, Modellstufe, Werkzeugaufrufe, abgeschnitten ja/nein, Werkzeug-Limit bzw. Grund für den regelbasierten Modus und KI-Fehlercode (z. B. `sampling_disabled` bei Gästen, deren Organisation Claude nicht freigibt) |
| K2/K3 Prognose 2027–2030 | Werkzeug `prognose_jahre` und regelbasierte Antwort: Trend (CAGR 2023–2026) je Publisher × Werbeform, Spanne aus schwächstem/stärkstem Jahreswachstum, Budgetlogik als Vergleich, Treibertrend, Monate 2027. 2026 = aktueller Forecast, Datenfehler durch Budgetwerte ersetzt. Immer als Schätzung gekennzeichnet; nur im Chat (K4) |
| K5 Systemanweisung | Rolle „erfahrener Controller und Sparringspartner“, heutiges Datum und Datenstand, Steuerungskontext, Bewertungspflicht (Einordnung, Risiken/Chancen, Empfehlung mit Begründung), Schwerpunkte je Abteilung (Brand, Controlling, Geschäftsführung), Prognoseregeln |
| K6 Modellstufe | „complex“ für Analyse-, Bewertungs- und Prognosefragen, sonst „default“; bei Werkzeug-Höchstzahl werden priorisierte Werkzeuge angeboten; abgeschnittene Antworten werden markiert |
| K7/K8 Lagebild | Beim Öffnen des Chats: Hinweise nach Euro-Wirkung (Budgetabweichungen, Datenfehler, Frühwarnung, nötige Aufholung, Vormonat, Vorjahr, Templates) und Ausblick 2027; je Abteilung unterschiedlich (GF 3 steuerungsrelevante, Brand 4 operative, Controlling 5 inkl. Datenqualität); Knopf „Lagebericht mit KI vertiefen“ |
| KI für Gäste | Läuft über das eigene Claude-Konto der betrachtenden Person (eigene Zustimmung und eigenes Kontingent); die Organisation eines Gastes kann es sperren. Die Diagnose zeigt den Grund |
| Tests | `tests/chat_testkatalog_sparring.py` (48 Fragen S001–S048) und Systemanweisungen je Abteilung in `tests/agentenlauf/` |

### KI-Chat Antwortgeschwindigkeit (Dez. 2026, Entscheidungen P1–P4, F1, M1)

Ursache der Wartezeit: nicht die Datenabfragen (alle 16 Werkzeuge zusammen unter 30 ms), sondern die Zahl der Modellrunden (jeder Werkzeugaufruf ist eine eigene Anfrage an Claude) und die Modellstufe.

| Punkt | Umsetzung |
|---|---|
| P1 Weniger Runden | Die Anweisung enthält bei jeder Frage einen frisch berechneten DATENSTAND (Kennzahlen, Werte je Publisher, 5 größte Auffälligkeiten, Frühwarnung, Prognose 2027; dieselben Rechenfunktionen wie die Werkzeuge). Unabhängige Werkzeuge ruft die KI gemeinsam in einer Runde auf |
| P2 Modellstufe | „complex“ nur für Prognose, Bewertung, Empfehlung, Strategie, Priorisierung und Lagebericht; sonst „default“ mit Link „Gründlicher analysieren (langsamer)“ |
| P3 Fortschritt | Statuszeile „Liest Kennzahlen … · 12 s“ mit Knopf „Stopp“; gestoppte Antworten bleiben als Teilantwort stehen |
| P4 Ergebnisgröße | Rechenweg in `kontext_lesen` nur mit `mitRechenweg: true`; `auffaelligkeiten_suchen` standardmäßig 6 Fälle, Verlauf nur auf Wunsch; Gesprächsverlauf 8 statt 12 Nachrichten |
| F1 Schwachstellen | kein Sprung ans Ende nach KI-Antworten; Teilantwort bei Verbindungsabbruch mit „Erneut fragen“; Trennlinie und Hinweis an die KI bei geänderter Auswahl; eigene Meldung beim Nutzungslimit; Diagnose mit Runden, „erster Text nach … s“ und Gesamtzeit |
| M1 Vergleich | Qualitätsvergleich alt/neu mit 12 Testfragen im [Testbericht](tests/Testbericht_KI-Chat.md); Live-Zeiten über die Diagnosezeile |

### Chat-Oberfläche und Schriftbild (Dez. 2026, Entscheidungen G1–G2, S1–S2, H1–H2, V1–V2, K1)

| Punkt | Umsetzung |
|---|---|
| G1 Vergrößern | Nur ein Symbol im Chatkopf (vier Ecken, Hinweis „Chat vergrößern / verkleinern“). Große Ansicht = halbe Seite neben dem Dashboard; das Menü klappt dabei automatisch ein, Kennzahlkacheln stehen zweispaltig und werden nicht mehr abgeschnitten. Unter 1100 px Vollbild |
| G2 Normalgröße | 480 × bis 780 px (vorher 420 × 680) |
| S1 Schriftskala | Kennzahl 30 · Seitentitel 26 · App- und Dialogtitel 19 · Abschnitt/Karte 14 fett · Fließtext 13 (Zeilenabstand 1,5) · Tabelle/Bedienung 12 · Kleintext 11 px; Stärken 400/600/700/800. Gilt für Dashboard und Chat (normal und groß gleich) |
| S2 Formeln | Rechenwege bleiben in Festbreitenschrift |
| H1/H2 KI-Hinweis | Startfenster mit „Verstanden – KI aktivieren“ / „Verstanden – ohne KI“; ein Klick bestätigt die Kenntnisnahme. Einmal je Sitzung (Tab), auch nach Neuladen nicht erneut |
| V1 Lange Antworten | Nach einer Antwort steht die Frage oben, darunter der Anfang der Antwort (statt Sprung ans Ende) |
| V2 Vorschläge | In der Normalgröße eingeklappt, in der großen Ansicht bis zur ersten Frage offen |
| K1 KI-Nachweis | Live-Prüfliste im [Testbericht](tests/Testbericht_KI-Chat.md); Diagnosezeile unter jeder Antwort zeigt KI-Modus und Werkzeugaufrufe |

### KI-Chat Bedienung und Funktionsprüfung (Dez. 2026, Entscheidungen U1–U4, T1–T3)

| Punkt | Umsetzung |
|---|---|
| U1 Hinweis zur KI | Beim ersten Öffnen des Prototyps ein Startfenster mit KI-Hinweis und Datenschutzhinweis; Auswahl „KI aktivieren“ oder „Ohne KI fortfahren“ (jederzeit über das Kennzeichen im Chatkopf änderbar) |
| T3 Kennzeichen | „KI AKTIV“, „KI BEREIT – aktivieren“ (KI verfügbar, aber nicht eingeschaltet) oder „OHNE KI“ (lokal geöffnet, gesperrt oder abgelehnt) |
| U2 Vorschläge | Leiste „Vorschläge (n)“ unter dem Verlauf, einklappbar; nach der ersten Frage automatisch eingeklappt, damit sie keine Antworten verdecken |
| U3 Antwortstil | Auswahl „Antwortstil“ (Brand / Controlling / Geschäftsführung) im Chatkopf. Antworten gelten nur für die gewählte Abteilung, ohne Abschnitte für andere Rollen; ein Wechsel erscheint nur als Trennlinie im Verlauf |
| U4 Chat vergrößern | Knopf „⤢ Größer / ⤡ Kleiner“: breites Seitenpanel, das Dashboard bleibt daneben bedienbar; unter 1100 px Breite Vollbild |
| T1 Werkzeuge | 16 lesende Werkzeuge (Plattformgrenze); der Rechenweg des Prototyps steckt jetzt in `kontext_lesen` (Feld `rechenweg`) |
| T2 Fehlerbehebung | `trend_vorschlag` beachtet den Werbeform-Filter; Out-Stream-Reichweite (PI) in den Treibern; Szenario „TKP In-Stream +3 %“ wirkt nur auf In-Stream |
| Funktionsprüfung | 12 freie Fragen, die nicht im Testkatalog stehen: KI-Modus 12 von 12 mit Dashboard-Daten beantwortet (Prognose, Bewertung, Empfehlung, Hinweise), regelbasierter Ersatz 4 von 12 – siehe [Testbericht](tests/Testbericht_KI-Chat.md) |

### KI-Assistent (Claude) im Chat

Im Online-Prototyp auf claude.ai beantwortet ein KI-Assistent (Claude) Fragen frei, mit Gesprächsverlauf und Rückfragen.

- **Sicherheitsabfrage:** Vor der ersten Nutzung bestätigt die Person, dass Fragen und die dafür abgefragten (fiktiven) Dashboard-Werte an Claude übermittelt werden. Ohne Zustimmung, lokal geöffnet oder bei Nutzungslimit arbeitet der regelbasierte Assistent. Die Entscheidung fällt im Startfenster (einmal je Sitzung, mit Bestätigung „Verstanden“); Umschalten über das Kennzeichen „KI AKTIV / KI BEREIT / OHNE KI“ im Chatkopf.
- **Nur lesende Werkzeuge (16):** Kennzahlen, Aufschlüsselung, Treiber, Szenario-Rechnung, Zielwertsuche, Datenqualität, GuV-Überleitung, Maßnahmen aus Daten, Trendvorschlag, Freigabestand, Vorjahr, **Auffälligkeiten** (alle Publisher × Werbeformen mit Treibern und Art der Abweichung), **Verlauf FC I–IV**, **Prognose 2027–2030**, **Kontext mit Rechenweg des Prototyps** und **Suche in der Wissensbasis**. Sie nutzen dieselben Rechenfunktionen wie das Dashboard und verändern nachweislich nichts.
- **Regeln:** Zahlen nur aus den Werkzeugen; Empfehlungen als „Vorschlag“ mit bezifferter Wirkung; Schätzungen nur, wenn aus den Daten ableitbar, als „Schätzung auf Basis der Dashboard-Daten“ mit Methode und Annahmen; **keine Aktionen** (Filter, Konfiguration, Varianten, Freigaben, Übergabe bleiben beim Menschen).
- **Analysen:** feste Gliederung – Kernaussage, Befund (belegt), Treiber und Zusammenhänge, mögliche Ursachen getrennt nach „durch Daten gestützt“ und „Vermutung – zu prüfen bei …“, Handlungsoptionen (Vorschlag) mit Wirkung, Datenbasis und Grenzen.
- **Fachfragen und Vorlesungsunterlagen:** Antwort in drei Teilen – Rechenweg im Prototyp, „Laut Vorlesungsunterlagen (Teil, Folie)“, eigene Schlussfolgerung. Die Wissensbasis wird im Bereich „Methodik & Annahmen“ als JSON-Datei **nur im eigenen Browser** geladen. Vorlesungsunterlagen sind urheberrechtlich geschützt und gehören nicht ins Repository (`.gitignore`) oder in geteilte Fassungen. Ohne Wissensbasis sagt der Chat das offen.
- **Tests:** `tests/` enthält 600 Testfragen (300 Analyse-, 300 Empfehlungs-/Schätzfragen), die Werkzeug-Schnittstelle `ki_tools_cli.js`, die automatische Nachprüfung `pruefe_ergebnisse.js` und den [Testbericht](tests/Testbericht_KI-Chat.md): nach Agentenlauf und Nachtest 595 von 600 Fragen erfüllt, 5 teilweise, keine erfundenen Zahlen, keine ausgeführten Aktionen.

### Controlling-Chat

Pinker Button **AI Assistant** unten rechts öffnet den Chat als schwebendes Fenster (Handy: Vollbild). Schließen per ✕, Button oder Esc. Aktionen im Dashboard, die eine Chat-Analyse starten, öffnen ihn automatisch.

### Endgeräte

| Gerät | Darstellung |
|---|---|
| Handy (bis 760 px) | Filter untereinander, Navigation als wischbare Leiste, Button „Templates“ öffnet die Template-Auswahl als Panel von unten, Detailfenster und Chat als Vollbild, Tabellen scrollen im eigenen Rahmen |
| Tablet / kleiner Laptop (bis 1180 px) | schmalere Navigation, Diagramme untereinander |
| Laptop | Standardlayout: Navigation links, Dashboard rechts |
| Großer Bildschirm (ab 1700 px) | größere Schrift und Abstände, volle Breite |

## Änderungsprotokoll

| PR | Änderung |
|---|---|
| [#1](https://github.com/susannamuedop/Controlling-Projekt-/pull/1) | RTL-Corporate-Design mit Pink als Akzentfarbe (Dashboard, Dokumentation HTML/PDF) |
| [#2](https://github.com/susannamuedop/Controlling-Projekt-/pull/2) | Responsive Ansicht, Chat als Button unten rechts, Hinweise per Klick/Hover |
| [#3](https://github.com/susannamuedop/Controlling-Projekt-/pull/3) | Templates in der Navigation als Mehrfachauswahl, Prozess-Schritte anklickbar |
| [#4](https://github.com/susannamuedop/Controlling-Projekt-/pull/4) | Template-Auswahl auf dem Handy (Auswahl-Panel) |
| [#6](https://github.com/susannamuedop/Controlling-Projekt-/pull/6) | Überarbeitung nach Controlling-Austausch: Publisher intern/extern und O&O, Provisionssatz je Publisher, GuV-relevanter Betrag, Statusübersicht, Publisher-Vergleich, Datenquellen, Konfiguration, Übergabe an die FiBu statt SAP-Upload |
| [#7](https://github.com/susannamuedop/Controlling-Projekt-/pull/7) | Plausibles Vorjahr (IST 2025) je Werbeform mit Saison und Sondereffekten; „Vorjahr einblenden“ in allen Übersichten |
| [#8](https://github.com/susannamuedop/Controlling-Projekt-/pull/8) | Darstellung nach Controller-Feedback: 4 Kästen mit beiden Vergleichen beim Forecast, eindeutige Abweichungen, Ist vs. Budget YTD, Zeitraum-Hinweis, weitere Kosten in der GuV-Überleitung, Vorjahr links, einheitlich Mio. €; neues Design (abgerundet, minimalistisch); Vorjahr IST 2025 als Version und Menüpunkt |
| [#9](https://github.com/susannamuedop/Controlling-Projekt-/pull/9) | KI-Assistent (Claude) im Chat mit nur lesenden Werkzeugen, Zustimmung und Testkatalog |
| [#10](https://github.com/susannamuedop/Controlling-Projekt-/pull/10) | Verbesserungen E1–E12: Frühwarnung, Ampel-Begründung, ein Wortschema, Vorlesungsunterlagen, Layout, Farben, Einklappen, Power-BI-Weg |
| [#11](https://github.com/susannamuedop/Controlling-Projekt-/pull/11) | Fiktive Vorjahreswerte 2023 und 2024 mit Excel |
| [#12](https://github.com/susannamuedop/Controlling-Projekt-/pull/12) | KI-Chat als Controlling-Sparringspartner: Prognose 2027–2030, Bewertung, Abteilungen, Lagebild, Diagnose |
| [#13](https://github.com/susannamuedop/Controlling-Projekt-/pull/13) | Gelbe Ampel #f2b600 |
| [#14](https://github.com/susannamuedop/Controlling-Projekt-/pull/14) | Startfenster mit KI-Hinweis, Antwortstil, einklappbare Vorschläge, großer Chat, 16 Werkzeuge |
| [#15](https://github.com/susannamuedop/Controlling-Projekt-/pull/15) | Symbol zum Vergrößern, halbe Seite, einheitliche Schriftskala, Hinweis mit Bestätigung je Sitzung |
| [#16](https://github.com/susannamuedop/Controlling-Projekt-/pull/16) | Schnellere KI-Antworten: Datenstand, gebündelte Werkzeuge, gezielte Modellstufe, Fortschritt und Stopp |

Online-Ansicht des Prototyps: Claude-Artefakt „Umsatz-Forecast-Cockpit“ (wird mit jedem Merge aktualisiert).

> **Hinweis:** KI-Prototyp. Ergebnisse können Fehler enthalten und müssen vor Freigabe durch Controlling und Geschäftsführung geprüft werden. Keine produktive Systemanbindung.
