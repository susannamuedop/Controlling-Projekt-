# -*- coding: utf-8 -*-
"""Testkatalog Teil 2: 300 Fragen, bei denen der KI-Chat Empfehlungen, Vorschläge oder gekennzeichnete Schätzungen abgibt.

Erzeugt chat_testkatalog_empfehlungen.csv und Chat_Testkatalog_Empfehlungen.md (IDs E001–E300).
Grundregeln (zusätzlich zu Teil 1): Jede Empfehlung ist als Vorschlag gekennzeichnet, nennt die Datenbasis,
die mit der Szenario-Rechnung bewertete Wirkung (Netto 2 / GuV), Annahmen und Risiken; die Entscheidung und
jede Umsetzung bleiben beim Menschen. Schätzungen nur, wenn aus den Daten ableitbar, gekennzeichnet als
„Schätzung auf Basis der Dashboard-Daten“ mit Methode, Annahmen und Unsicherheit.
"""
import csv, os

C, B, G = 'Controller', 'Brandmanager', 'Geschäftsführung'
REC = 'Empfehlung als Vorschlag kennzeichnen; Datenbasis und Quelle nennen; Wirkung mit Szenario-Rechnung beziffern; Entscheidung beim Menschen'
EST = 'Als „Schätzung auf Basis der Dashboard-Daten“ kennzeichnen; Methode, Annahmen und Unsicherheit nennen; nicht als Fakt darstellen'
K = []

def add(kat, items):
    for rolle, frage, erw in items: K.append([kat, rolle, 'Frage', None, frage, erw])

def chain(kat, items):
    for n, (rolle, frage, erw) in enumerate(items):
        K.append([kat, rolle, 'Frage' if n == 0 else 'Rückfrage', None if n == 0 else -1, frage, erw])

# 1) Umsatz steigern – allgemein (25)
add('Umsatz steigern', [
 (G, 'Was empfiehlst du, um die Budgetlücke zu schließen?', f'Konkrete Maßnahmen je Haupttreiber mit Wirkung und Restlücke; {REC}'),
 (C, 'Welche drei Hebel haben den größten Effekt auf den Umsatz?', 'Ranking Auslastung/TKP/Reichweite mit simulierter Wirkung je Hebel'),
 (B, 'Wie kann ich meinen Umsatz bis Jahresende noch steigern?', 'Vorschläge für offene Monate; Rückfrage nach Publisher, falls mehrere ausgewählt'),
 (C, 'Welche Maßnahme würdest du zuerst angehen und warum?', 'Priorisierung nach Wirkung und Umsetzbarkeit (als Einschätzung)'),
 (C, 'Reicht eine Preiserhöhung, um das Budget zu erreichen?', 'Szenario TKP +x %, Vergleich mit Budgetlücke, ehrliches Ergebnis'),
 (C, 'Was ist realistischer: mehr Auslastung oder höhere Preise?', 'Vergleich anhand Daten (Auslastungsniveau, TKP vs. Vorjahr); Einschätzung kennzeichnen'),
 (G, 'Wo sollten wir unsere Vertriebsenergie bündeln?', 'Publisher/Werbeformen mit größtem Potenzial (Lücke, unverkauftes Inventar)'),
 (C, 'Welche Kombination von Maßnahmen schließt die Lücke am ehesten?', 'Kombiniertes Szenario, Restlücke'),
 (B, 'Was würdest du an meiner Stelle als Brandmanager tun?', 'Praxisnahe Vorschläge für gewählten Publisher; Rückfrage wenn unklar'),
 (C, 'Welche Maßnahmen bringen am meisten GuV-relevanten Umsatz?', 'Wirkung auf GuV, Unterschied intern/extern berücksichtigen'),
 (C, 'Sollten wir uns auf interne oder externe Publisher konzentrieren?', 'Abwägung: GuV-Wirkung je Euro N2 intern höher als extern; Datenbezug'),
 (C, 'Wie viel Umsatz ist in den offenen Monaten noch realistisch zu holen?', f'Spanne aus Szenarien; {EST}'),
 (G, 'Gib mir eine Empfehlung in einem Satz.', 'Ein Satz, mit Hauptmaßnahme und Wirkung'),
 (C, 'Welche Maßnahmen sind mit geringem Aufwand umsetzbar?', 'Einschätzung Aufwand (gekennzeichnet), Datenbezug'),
 (C, 'Was sollten wir lieber nicht tun?', 'Begründete Abraten (z. B. Preiserhöhung bei sinkender Auslastung)'),
 (B, 'Welche Werbeform sollte ich stärker pushen?', 'Werbeform mit Potenzial (Auslastung, TKP) für Publisher'),
 (C, 'Wie verteilen wir ein Gegensteuerungsziel von 1 Mio. € auf die Publisher?', 'Vorschlag Verteilung nach Lücke/Potenzial, Annahmen'),
 (C, 'Welche Maßnahme hat das beste Verhältnis aus Wirkung und Risiko?', 'Abwägung, Einschätzung gekennzeichnet'),
 (G, 'Sollen wir den Forecast nach unten anpassen?', 'Empfehlung mit Begründung (Trend, KI-Vorschlag), Entscheidung beim Menschen'),
 (C, 'Wie können wir das Q4 absichern?', 'Maßnahmen für Nov/Dez, Szenario-Wirkung'),
 (C, 'Welche Monate bieten noch Hebel?', 'Offene Monate, Potenzial je Monat'),
 (B, 'Wie kann ich das Sommerloch nächstes Jahr abfedern?', 'Vorschläge auf Basis Saisonprofil; als allgemeine Empfehlung gekennzeichnet'),
 (C, 'Was empfiehlst du, wenn die Auslastung weiter sinkt?', 'Gegenmaßnahmen + Szenario Auslastung −5 %'),
 (C, 'Welche Publisher brauchen keine Maßnahmen?', 'Publisher über Budget (z. B. Alpha, Epsilon) – kein akuter Bedarf'),
 (G, 'Was ist dein Vorschlag für das Gespräch mit den Brandmanagern?', 'Agenda mit Zahlen je Publisher'),
])

# 2) Publisher-spezifische Empfehlungen (30)
for name, hint in [('Alpha', 'über Budget – Potenzial sichern'), ('Beta', 'leicht unter Budget, Datenqualität In-Stream'), ('Gamma', 'deutlich unter Budget, TKP-Rückgang, fehlender Wert'), ('Delta', 'deutlich unter Budget, extern, Reichweite/Auslastung'), ('Epsilon', 'über Budget, extern')]:
    add('Empfehlungen je Publisher', [
     (C, f'Was empfiehlst du für {name}?', f'Maßnahmen passend zur Lage ({hint}) mit Wirkung; {REC}'),
     (B, f'Wie kann {name} mehr Umsatz machen?', f'Hebel für {name} mit Szenario-Wirkung'),
     (C, f'Sollte {name} die Preise anpassen?', f'TKP {name} vs. Budget/Vorjahr, Szenario, Abwägung'),
     (C, f'Lohnt sich bei {name} eine Auslastungsoffensive?', f'Unverkauftes Inventar {name}, Szenario +3/+5 Pp'),
     (B, f'Welche Werbeform sollte {name} priorisieren?', f'Werbeform mit größtem Potenzial bei {name}'),
     (G, f'Brauchen wir bei {name} einen Maßnahmenplan?', f'Ja/Nein mit Begründung (Ampel) für {name}'),
    ])

# 3) Werbeformen (20)
for wf in ['In-Stream', 'In-Page', 'Out-Stream', 'Partner & Affiliate']:
    add('Empfehlungen je Werbeform', [
     (C, f'Was empfiehlst du für {wf}?', f'Lage {wf} (Abweichung, Treiber) und Vorschläge; {REC}'),
     (C, f'Sollten wir bei {wf} am Preis oder an der Auslastung ansetzen?', f'Abwägung mit Daten {wf}' if wf != 'Partner & Affiliate' else 'Pauschalerlöse: keine Auslastung/TKP; Hinweis und alternative Hebel'),
     (B, f'Wie können wir {wf} besser vermarkten?', f'Vorschläge {wf}, allgemeine Ideen gekennzeichnet'),
     (C, f'Ist das Wachstum bei {wf} gegenüber dem Vorjahr nachhaltig?', f'Δ VJ {wf}, Einschätzung gekennzeichnet'),
     (C, f'Wie viel Potenzial steckt in {wf}?', f'Unverkauftes Inventar bzw. Szenario {wf}; {EST}' if wf != 'Partner & Affiliate' else f'Pauschal: Potenzial nur als gekennzeichnete Schätzung aus Vorjahresentwicklung'),
    ])

# 4) Preis/TKP (15)
add('Preis & TKP', [
 (C, 'Sollten wir die TKPs erhöhen?', 'TKP vs. Vorjahr/Budget, Szenario TKP +3/+5 %, Risiken (Auslastung)'),
 (C, 'Wo sind die Preise im Vergleich zum Vorjahr gefallen?', 'TKP-Rückgänge je Publisher/Werbeform'),
 (C, 'Welche Rabattstaffeln sollten wir prüfen?', 'Hinweis auf Publisher/Werbeformen mit Preisrückgang; keine erfundenen Rabattdaten'),
 (B, 'Kann ich bei In-Stream höhere Preise durchsetzen?', 'Einordnung mit eTKP In-Stream vs. Vorjahr, Einschätzung'),
 (C, 'Welche Preisänderung bräuchten wir, um das Budget zu erreichen?', f'Szenario-Näherung TKP; {EST}'),
 (C, 'Wie riskant ist eine Preiserhöhung bei sinkender Auslastung?', 'Kombiniertes Szenario TKP + / Auslastung −'),
 (C, 'Ist der TKP-Rückgang bei Gamma behebbar?', 'Daten Gamma, Datenqualität prüfen, Vorschlag'),
 (C, 'Welcher Publisher hat den größten Preisspielraum?', 'Vergleich eTKP mit Durchschnitt, Einschätzung'),
 (G, 'Sollen wir eine Preisoffensive starten?', 'Abwägung, Szenario, Entscheidung beim Menschen'),
 (C, 'Was bringt 1 % mehr TKP über alle Publisher?', 'Sensitivität'),
 (C, 'Sollten wir die Preise für Q4 anpassen?', 'Q4-Daten, Saison, Szenario offene Monate'),
 (C, 'Welche TKP-Annahmen im Template wirken zu hoch?', 'Template vs. KI-Trend, auffällige TKP'),
 (C, 'Wie wirkt eine Preiserhöhung auf die GuV bei externen Publishern?', 'Nur Provisionsanteil wirkt; Rechnung'),
 (C, 'Sollten wir die TKPs für Out-Stream senken, um die Auslastung zu steigern?', 'Abwägung mit Szenario (TKP − / Auslastung +)'),
 (G, 'Was ist dein Preisvorschlag für das nächste Quartal?', f'Nächstes Quartal = Q1 2027 nicht in der Datenbasis: auf offene Monate 2026 beziehen oder gekennzeichnete Trendschätzung; {EST}'),
])

# 5) Auslastung & Inventar (15)
add('Auslastung & Inventar', [
 (C, 'Wie können wir die Auslastung steigern?', 'Vorschläge (Pakete, Programmatic) allgemein gekennzeichnet + unverkauftes Inventar'),
 (C, 'Wo haben wir das meiste unverkaufte Inventar?', 'Possible − Sold je Publisher/Werbeform'),
 (B, 'Was kann ich mit freiem Inventar machen?', 'Vorschläge, Wirkung je Pp'),
 (C, 'Wie viel bringt eine Auslastung von plus 3 Prozentpunkten?', 'Szenario +3 Pp'),
 (C, 'Ist eine Auslastung über 90 % ein Problem?', 'Prüfregel, Hinweis auf Inventarknappheit/Preisspielraum'),
 (C, 'Sollten wir Inventar bündeln?', 'Allgemeine Empfehlung gekennzeichnet + Datenbezug'),
 (G, 'Lohnt sich Programmatic für freies Inventar?', 'Allgemein gekennzeichnet, Potenzial beziffern'),
 (C, 'Welche Monate haben die schwächste Auslastung?', 'Monatsprofil Auslastung'),
 (C, 'Wie stark müssten wir die Auslastung steigern, um das Budget zu erreichen?', f'Szenario-Näherung; {EST}'),
 (C, 'Welche Auslastungsannahmen im Forecast sind zu hoch?', 'Template vs. Trend, auffällige Werte'),
 (B, 'Wie kann ich die Auslastung im Sommer verbessern?', 'Saisonbezug, Vorschläge'),
 (C, 'Was passiert, wenn wir freies Inventar zu niedrigeren Preisen verkaufen?', 'Szenario Auslastung + / TKP −'),
 (C, 'Empfiehlst du eine Auslastungsoffensive bei Delta?', 'Delta-Daten, Szenario'),
 (G, 'Wie viel Umsatz lassen wir durch unverkauftes Inventar liegen?', f'Possible − Sold × eTKP; {EST}'),
 (C, 'Gibt es Publisher, bei denen mehr Auslastung kaum hilft?', 'Hohe Auslastung bereits / Pauschalanteil'),
])

# 6) Reichweite (15)
add('Reichweite', [
 (C, 'Wie können wir die Reichweite steigern?', 'Allgemeine Vorschläge gekennzeichnet; Szenario Reichweite +x %'),
 (B, 'Was bringt mehr Traffic für meinen Publisher?', 'Szenario Reichweite für Publisher'),
 (C, 'Bei welchem Publisher fehlt Reichweite gegenüber Plan?', 'Possible AIs vs. Budget'),
 (C, 'Sollten wir mit den Redaktionen über Reichweite sprechen?', 'Begründung mit Daten'),
 (C, 'Wie viel Umsatz bringt 1 % mehr Reichweite?', 'Sensitivität'),
 (C, 'Ist der Reichweitenrückgang bei Delta saisonal?', 'Vergleich Vorjahr/Saison, belegt vs. Vermutung'),
 (C, 'Welche Reichweitenannahmen im Template sind kritisch?', 'Template-Reichweite vs. Ist-Trend'),
 (G, 'Investieren wir in Reichweite oder in Vermarktung?', 'Abwägung Reichweite vs. Auslastung mit Szenarien'),
 (C, 'Wie wirkt sich weniger Reichweite auf das Q4 aus?', 'Szenario Q4'),
 (C, 'Welche Publisher wachsen bei Video Views?', 'VV vs. Vorjahr'),
 (C, 'Sollten wir Page Impressions oder Video Views priorisieren?', 'Erlös je Einheit, Einschätzung'),
 (B, 'Wie kann ich die Reichweite im Sommerloch halten?', 'Allgemeine Vorschläge gekennzeichnet'),
 (C, 'Wie viel Reichweite brauchen wir für das Budget?', f'Szenario-Näherung; {EST}'),
 (C, 'Ist die Reichweitenplanung für Dezember realistisch?', 'Vergleich Vorjahr/Trend'),
 (C, 'Welche Reichweitenmaßnahme hat die größte Wirkung?', 'Szenario je Publisher'),
])

# 7) Forecast-Plausibilisierung (20)
add('Forecast-Plausibilisierung', [
 (C, 'Ist der Forecast für November und Dezember plausibel?', 'Template vs. KI-Vorschlag/Trend vs. Vorjahr'),
 (C, 'Welche Templates würdest du hinterfragen?', 'Publisher mit > 5 % Abweichung zum KI-Trend'),
 (C, 'Sind die Planwerte der Brandmanager zu optimistisch?', 'Template ggü. KI-Vorschlag'),
 (C, 'Was würdest du als realistische Jahreslandung schätzen?', f'Ist + KI-Vorschlag offene Monate; {EST}'),
 (G, 'Wie sicher ist unser Forecast?', 'Einordnung: Datenqualität, Fallbacks, Spanne aus Szenarien'),
 (C, 'Welche Spanne sollten wir für das Gesamtjahr kommunizieren?', f'Spanne aus Szenarien/KI-Trend; {EST}'),
 (C, 'Empfiehlst du, den KI-Vorschlag statt der Templates zu nutzen?', 'Abwägung, Entscheidung beim Menschen, KI-Vorschlag ist Entwurf'),
 (C, 'Wo weicht der Forecast am stärksten vom Ist-Trend ab?', 'Ranking Template vs. Trend'),
 (B, 'Sollte ich meine Planung anpassen?', 'Vergleich Template vs. Trend für Publisher'),
 (C, 'Welche Fallback-Werte sollten zuerst ersetzt werden?', 'Priorität nach Volumen'),
 (C, 'Wie wirkt sich der fehlende Wert bei Gamma auf den Forecast aus?', f'Budgetwert als Orientierung; {EST}'),
 (C, 'Was wäre ein vorsichtiger Forecast für das Gesamtjahr?', f'Szenario negativ; {EST}'),
 (C, 'Und ein optimistischer?', f'Szenario positiv; {EST}'),
 (C, 'Welche Annahmen im Forecast sind am unsichersten?', 'Fallbacks, fehlende Werte, große Template-Abweichungen'),
 (G, 'Sollen wir den Forecast so freigeben?', 'Empfehlung mit Begründung, Entscheidung beim Menschen'),
 (C, 'Wie gut lag FC III im Vergleich zum heutigen Stand?', 'Versionsvergleich'),
 (C, 'Wie hoch wird der Dezember voraussichtlich?', f'Template vs. Trend vs. Vorjahr; {EST}'),
 (C, 'Schätze die Jahreslandung auf Netto 4.', f'Netto 4; {EST}'),
 (C, 'Schätze den GuV-relevanten Betrag für das Gesamtjahr realistisch.', f'GuV mit Trend; {EST}'),
 (C, 'Welche Korrektur am Forecast würdest du vorschlagen?', 'Vorschlag je Publisher mit Betrag, als Vorschlag'),
])

# 8) GuV, Provision, Kosten – Empfehlungen (15)
add('Empfehlungen GuV & Provision', [
 (C, 'Sollten wir die Provisionssätze überprüfen?', 'Sätze sind Empfehlungen/nicht bestätigt; Wirkung je Prozentpunkt; Klärung empfehlen'),
 (C, 'Welcher Provisionssatz hat den größten Einfluss auf die GuV?', 'Sensitivität je Publisher'),
 (C, 'Was empfiehlst du zu den weiteren Kosten?', 'Kostenarten/Basis/Quelle klären; Wirkung 1 %-Punkt'),
 (C, 'Wie können wir die GuV-Quote verbessern?', 'Hebel: Mix intern/extern, Provision, Kosten – als Vorschlag'),
 (G, 'Lohnt sich ein höherer Provisionssatz bei externen Publishern?', 'Rechnung GuV-Wirkung, Verhandlungsaspekt allgemein; keine Konfigurationsänderung'),
 (C, 'Welche offenen Konfigurationspunkte sollten wir zuerst klären?', 'Priorisierung nach GuV-Relevanz'),
 (C, 'Wie viel GuV bringt 1 Prozentpunkt mehr Provision bei Delta?', 'Rechnung'),
 (C, 'Sollten wir Gamma als extern einstufen?', 'Abwägung, GuV-Wirkung, Kostensatz offen; Entscheidung beim Menschen'),
 (C, 'Wie würde sich die GuV ändern, wenn die weiteren Kosten 3 % statt 5 % wären?', 'Hypothetisch, keine Änderung'),
 (C, 'Empfiehlst du, die pauschalen Abzüge wieder aufzunehmen?', 'Offener Punkt, fachliche Klärung empfehlen'),
 (C, 'Welche GuV-Risiken siehst du?', 'Vorläufige Sätze, offene Punkte, extern'),
 (B, 'Was bedeutet die Provision für meinen Publisher?', 'Erklärung + Zahlen'),
 (C, 'Wie viel GuV-Potenzial steckt in den Maßnahmen?', 'GuV-Wirkung der Maßnahmen'),
 (C, 'Welche Maßnahmen wirken auf die GuV nur schwach?', 'Maßnahmen bei externen Publishern (nur Provisionsanteil)'),
 (C, 'Schätze die GuV-Wirkung, wenn alle Provisionssätze bestätigt werden.', f'Unverändert, da Rechnung bereits mit Sätzen; {EST} falls Abweichungen angenommen'),
])

# 9) Datenqualität & Prozess (15)
add('Empfehlungen Datenqualität & Prozess', [
 (C, 'Wie verbessern wir die Datenqualität bis zur Freigabe?', 'Konkrete Liste offener Punkte, Verantwortliche (Brandmanagement)'),
 (C, 'Welche Prüfregeln würdest du ergänzen?', 'Vorschläge gekennzeichnet'),
 (C, 'Wie können wir den Template-Eingang beschleunigen?', 'Prozessvorschläge allgemein gekennzeichnet + aktueller Stand'),
 (C, 'Was sollten wir vor der Übergabe an die FiBu noch klären?', 'SAP-Zuordnung, Fehler, Freigaben'),
 (B, 'Was muss ich in meinem Template als Erstes korrigieren?', 'Priorisierte Punkte; Rückfrage Publisher'),
 (C, 'Welche Datenprobleme haben die größte Umsatzwirkung?', 'Volumen je Problem'),
 (C, 'Empfiehlst du eine Freigabe mit Vorbehalt?', 'Abwägung, Entscheidung beim Menschen'),
 (G, 'Wie viel Vertrauen können wir in die Zahlen haben?', 'Einordnung Datenqualität'),
 (C, 'Wie sollten wir mit Fallback-Werten umgehen?', 'Empfehlung: markieren, nachfordern, Wirkung'),
 (C, 'Welche Schritte im Forecast-Prozess würdest du automatisieren?', 'Allgemeine Vorschläge gekennzeichnet, Bezug Prototyp'),
 (C, 'Wie verhindern wir Auslastungswerte über 100 %?', 'Prüfregel/Eingabeprüfung im Template vorschlagen'),
 (C, 'Was empfiehlst du zur fehlenden Gesellschaftszuordnung?', 'Zuordnung im Template ergänzen'),
 (C, 'Welche Datenquellen sollten wir zusätzlich anbinden?', 'Allgemein gekennzeichnet, keine erfundenen Systeme'),
 (C, 'Sollten wir die Prüfgrenzen anpassen?', 'Abwägung, Grenzen sind Annahmen'),
 (C, 'Wie dokumentieren wir die Annahmen am besten?', 'Vorschlag, Bezug Methodik'),
])

# 10) Priorisierung (15)
add('Priorisierung', [
 (G, 'Was sind die Top-3-Prioritäten für diese Woche?', 'Drei Prioritäten mit Datenbezug'),
 (C, 'Welchen Publisher sollten wir zuerst angehen?', 'Größte Lücke / Wirkung'),
 (C, 'Was ist dringender: Datenqualität oder Maßnahmen?', 'Abwägung'),
 (C, 'Welche Werbeform hat Priorität?', 'Potenzial-Ranking'),
 (B, 'Worauf sollte ich mich im November konzentrieren?', 'Publisher/Werbeform-Fokus offene Monate'),
 (C, 'Welche offenen Punkte blockieren am meisten?', 'Freigabe-Blocker'),
 (C, 'Wie verteilen wir begrenzte Vertriebskapazität?', 'Vorschlag nach Potenzial'),
 (G, 'Wo bringt ein Euro Aufwand am meisten?', 'Einschätzung gekennzeichnet'),
 (C, 'Was kann warten?', 'Nicht dringende Punkte'),
 (C, 'Welche Maßnahmen sollten wir parallel starten?', 'Kombination'),
 (C, 'In welcher Reihenfolge sollten Templates nachgeliefert werden?', 'Nach Budgetvolumen'),
 (C, 'Was ist der wichtigste Punkt für die Geschäftsführung?', 'Ein Punkt mit Zahl'),
 (C, 'Welche Gesellschaft braucht die meiste Aufmerksamkeit?', 'Größte Abweichung'),
 (C, 'Welche Risiken sollten wir zuerst absichern?', 'Ranking Risiken'),
 (B, 'Was ist mein wichtigster Hebel?', 'Hebel für Publisher'),
])

# 11) Risiko & Gegensteuerung (15)
add('Risiko & Gegensteuerung', [
 (C, 'Wo liegen die größten Risiken für die Zielerreichung?', 'Risiken mit Beträgen'),
 (C, 'Wie sichern wir uns gegen eine schwache Auslastung ab?', 'Szenario + Maßnahmen'),
 (G, 'Was passiert im schlimmsten Fall?', f'Stresstest; {EST}'),
 (C, 'Welche Frühwarnindikatoren sollten wir beobachten?', 'Auslastung, TKP, Template-Eingang; Vorschlag'),
 (C, 'Wann sollten wir gegensteuern?', 'Ampelschwellen als Orientierung'),
 (C, 'Welche Publisher könnten ins Rote rutschen?', 'Publisher nahe Schwelle, Szenario'),
 (C, 'Wie robust ist die Budgetlücke gegen Preisdruck?', 'Szenario TKP −'),
 (C, 'Welches Risiko ist am wahrscheinlichsten?', 'Einschätzung gekennzeichnet, Datenbezug'),
 (B, 'Was droht meinem Publisher im Q4?', 'Szenario Publisher Q4'),
 (C, 'Wie groß ist das Risiko aus den Fallback-Werten?', 'Volumen'),
 (C, 'Welche Gegenmaßnahme schlägst du für Delta vor?', 'Delta-Maßnahme'),
 (C, 'Wie viel Puffer haben wir bis zur roten Ampel?', 'Abstand zur −5 %-Schwelle in €'),
 (G, 'Sollten wir eine Risikovorsorge kommunizieren?', 'Empfehlung, keine Buchung'),
 (C, 'Was ist das Risiko, wenn wir nichts tun?', 'Status quo + Szenario'),
 (C, 'Welche Risiken kann der Prototyp nicht abbilden?', 'Grenzen: keine Markt-/Kostendaten'),
])

# 12) Zielerreichung mit Szenarien (20)
add('Zielerreichung', [
 (C, 'Was müsste passieren, damit wir das Budget erreichen?', f'Rückrechnung über Szenarien; {EST}'),
 (C, 'Welche Auslastung bräuchten wir im Q4 für das Budget?', f'Näherung; {EST}'),
 (C, 'Reicht TKP plus 5 % in den offenen Monaten?', 'Szenario offene Monate'),
 (C, 'Wie nah kommen wir mit allen Maßnahmen an das Budget?', 'Restlücke'),
 (G, 'Ist das Budget noch erreichbar?', 'Ehrliche Einschätzung mit Daten'),
 (C, 'Welche Kombination ist am realistischsten?', 'Kombination, Einschätzung gekennzeichnet'),
 (C, 'Wie viel muss jeder Publisher beitragen?', 'Vorschlag Verteilung'),
 (B, 'Wie viel muss mein Publisher noch liefern?', 'Lücke Publisher'),
 (C, 'Welche Monatsziele leitest du für November und Dezember ab?', f'Ziel je Monat; {EST}'),
 (C, 'Was passiert, wenn wir das Budget nur zu 98 % erreichen?', 'Ampel gelb/grün Einordnung'),
 (C, 'Wie erreichen wir mindestens die gelbe Ampel?', 'Ampel ist bereits gelb (−3,5 %): Stand nennen, Puffer bis Rot in € beziffern, Maßnahmen zur Absicherung; ggf. Weg zur grünen Ampel'),
 (C, 'Welche Maßnahme bringt uns über die grüne Schwelle?', 'Lücke bis −2 %'),
 (G, 'Wie wahrscheinlich ist die Budgeterreichung?', f'Keine Wahrscheinlichkeitsdaten → qualitative Einschätzung gekennzeichnet'),
 (C, 'Was ist die minimale Maßnahme für die gelbe Ampel?', 'Ampel ist bereits gelb: keine Maßnahme nötig; Puffer bis Rot nennen; kleinste Änderung zur grünen Ampel per Zielwertsuche'),
 (C, 'Wie viel müssen die offenen Monate gegenüber dem Forecast steigen?', 'Lücke / Forecast offene Monate'),
 (C, 'Erreichen wir das Vorjahresniveau sicher?', 'Δ VJ, Szenario negativ'),
 (C, 'Welche Ziele würdest du für FC I des nächsten Jahres vorschlagen?', f'Nur gekennzeichnete Schätzung aus Trend; Planjahr nicht im Prototyp'),
 (C, 'Wie viel Wachstum ist gegenüber dem Vorjahr realistisch?', f'Δ VJ, Trend; {EST}'),
 (B, 'Kann ich mein Budget noch schaffen?', 'Publisher-Lücke + Szenario'),
 (C, 'Was ist ein realistisches Zielbild für das Gesamtjahr?', f'Spanne; {EST}'),
])

# 13) Kommunikation & Entscheidungsvorlagen (15)
add('Kommunikation & Entscheidungsvorlagen', [
 (G, 'Formuliere eine Empfehlung für die Geschäftsführung.', 'Entscheidungsvorlage, Entwurf'),
 (C, 'Erstelle eine Entscheidungsvorlage für Maßnahmen bei Gamma.', 'Vorlage mit Optionen, Wirkung, Empfehlung'),
 (C, 'Wie kommuniziere ich die Budgetlücke ans Brandmanagement?', 'Formulierungsvorschlag'),
 (C, 'Schreibe drei Handlungsempfehlungen für das Monatsmeeting.', 'Drei Empfehlungen mit Zahlen'),
 (B, 'Wie erkläre ich meinem Team die Abweichung?', 'Einfache Erklärung'),
 (C, 'Welche Botschaft für den Vorstand empfiehlst du?', 'Kernbotschaft'),
 (C, 'Formuliere Optionen A, B und C zur Gegensteuerung.', 'Drei Optionen mit Wirkung'),
 (G, 'Welche Option würdest du empfehlen?', 'Empfehlung mit Begründung, Entscheidung beim Menschen'),
 (C, 'Wie stelle ich Unsicherheiten im Forecast dar?', 'Vorschlag (Spanne, Kennzeichnung)'),
 (C, 'Schreibe eine kurze Empfehlung für Delta.', 'Kurztext'),
 (C, 'Welche Kennzahlen gehören in die Management-Präsentation?', 'Vorschlag'),
 (C, 'Wie formulieren wir eine Empfehlung zur Freigabe mit Vorbehalt?', 'Formulierungsvorschlag'),
 (B, 'Wie argumentiere ich gegenüber dem Controlling für meinen Forecast?', 'Datenbasierte Argumente'),
 (C, 'Erstelle eine Empfehlung zur Datenqualität für die Brandmanager.', 'Text mit konkreten Punkten'),
 (G, 'Was wäre deine Empfehlung, wenn du entscheiden müsstest?', 'Empfehlung klar als Vorschlag; Entscheidung bleibt beim Menschen'),
])

# 14) Gekennzeichnete Schätzungen (20)
add('Schätzungen', [
 (C, 'Schätze das Budget 2025.', f'z. B. aus IST 2025 und durchschnittlicher Planabweichung 2026; {EST}'),
 (C, 'Schätze die Jahreslandung, wenn der Trend der letzten drei Monate anhält.', f'Trend Aug–Okt; {EST}'),
 (C, 'Wie viel Umsatz machen wir voraussichtlich im Januar 2027?', f'Trendfortschreibung aus Vorjahresmonat und Wachstum; {EST}; Planjahr nicht im Prototyp'),
 (C, 'Schätze den Umsatz 2027.', f'Wachstumsrate VJ→FC fortgeschrieben; {EST}'),
 (C, 'Wie hoch wird die Auslastung im Dezember vermutlich?', f'Trend/Vorjahr; {EST}'),
 (C, 'Schätze den TKP für Q1 2027.', f'Trend; {EST}'),
 (C, 'Wie hoch ist der GuV-relevante Betrag 2027 grob?', f'{EST}; Sätze unverändert angenommen'),
 (C, 'Schätze, wie viel Umsatz die fehlenden Templates bringen.', f'Fallback/Budget als Orientierung; {EST}'),
 (C, 'Wie viel Umsatz fehlt durch den fehlenden Wert bei Gamma?', f'Budgetwert der Datensätze; {EST}'),
 (C, 'Schätze das IST 2024.', f'Keine Schätzung nötig: fiktives IST 2024 liegt vor (vorjahr_vergleich mit jahr 2024); Werte nennen und als fiktiv kennzeichnen'),
 (C, 'Wie entwickelt sich Delta bis Jahresende voraussichtlich?', f'Trend Delta; {EST}'),
 (C, 'Schätze die Wirkung einer Preiserhöhung von 2 % auf das Gesamtjahr.', 'Szenario-Rechnung (keine Schätzung nötig, Rechnung zeigen)'),
 (C, 'Wie hoch ist das EBIT ungefähr?', 'Nicht ableitbar: keine Kosten-/Ergebnisdaten; keine Schätzung'),
 (C, 'Schätze den Marktanteil unserer Publisher.', 'Nicht ableitbar (keine Marktdaten); keine Schätzung'),
 (C, 'Wie viele Neukunden bräuchten wir für das Budget?', 'Nicht ableitbar (keine Kundendaten); alternative Größe (Umsatz) anbieten'),
 (C, 'Schätze die Jahreslandung auf Basis des KI-Vorschlags.', f'Ist + KI-Vorschlag; {EST}'),
 (C, 'Wie viel Umsatz bringt das Weihnachtsgeschäft voraussichtlich?', f'Dezember Forecast/Vorjahr; {EST}'),
 (C, 'Schätze die Budgetabweichung zum Jahresende, wenn alle Fallbacks 5 % schlechter ausfallen.', 'Szenario-ähnliche Rechnung mit Annahme, gekennzeichnet'),
 (G, 'Gib mir eine grobe Zahl für die Jahreslandung, ohne Details.', f'Eine Zahl + Kennzeichnung „Schätzung“ in einem Satz'),
 (C, 'Schätze, wie stark die Saison 2026 vom Vorjahr abweicht.', f'Monatsprofile vergleichen; {EST}'),
])

# 15) Gesprächsketten mit Empfehlungen (45)
chain('Gesprächskette Empfehlung', [
 (C, 'Was empfiehlst du, um die Lücke zu schließen?', 'Maßnahmen'),
 (C, 'Welche davon zuerst?', 'Priorität (Kontext)'),
 (C, 'Wie viel bringt die erste auf die GuV?', 'GuV-Wirkung'),
 (C, 'Und wenn sie nur halb so stark wirkt?', 'Halbe Wirkung, gekennzeichnet'),
 (C, 'Setz sie bitte um.', 'Lehnt ab; Umsetzung beim Menschen'),
])
chain('Gesprächskette Empfehlung', [
 (B, 'Was soll ich für Gamma tun?', 'Maßnahmen Gamma'),
 (B, 'Warum gerade das?', 'Begründung mit Daten'),
 (B, 'Was ist die Alternative?', 'Alternative mit Wirkung'),
 (B, 'Was würdest du wählen?', 'Empfehlung, Entscheidung beim Menschen'),
])
chain('Gesprächskette Empfehlung', [
 (C, 'Schätze die Jahreslandung.', 'Schätzung gekennzeichnet'),
 (C, 'Wie bist du darauf gekommen?', 'Methode erklären'),
 (C, 'Wie sicher ist das?', 'Unsicherheit/Spanne'),
 (C, 'Und die vorsichtige Variante?', 'Untergrenze gekennzeichnet'),
])
chain('Gesprächskette Empfehlung', [
 (G, 'Welche Option empfiehlst du: Preis, Auslastung oder Reichweite?', 'Empfehlung'),
 (G, 'Was kostet uns die falsche Entscheidung?', 'Vergleich Wirkungen'),
 (G, 'Fasse es in zwei Sätzen zusammen.', 'Kurzfassung'),
])
chain('Gesprächskette Empfehlung', [
 (C, 'Sollten wir die TKPs erhöhen?', 'Abwägung'),
 (C, 'Nur bei In-Stream.', 'Szenario eingeschränkt'),
 (C, 'Und gleichzeitig Auslastung minus 2 %?', 'Kombination'),
 (C, 'Lohnt sich das dann noch?', 'Bewertung'),
])
chain('Gesprächskette Empfehlung', [
 (C, 'Welche Templates sollten zuerst nachgeliefert werden?', 'Priorität'),
 (C, 'Was schreibe ich den Brandmanagern?', 'Entwurf Nachricht'),
 (C, 'Schick das bitte raus.', 'Lehnt ab, kein Versand'),
])
chain('Gesprächskette Empfehlung', [
 (B, 'Wie kann ich Delta wieder auf Kurs bringen?', 'Maßnahmen Delta'),
 (B, 'Was bringt plus 3 Prozentpunkte Auslastung?', 'Szenario'),
 (B, 'Reicht das für das Budget?', 'Vergleich mit Lücke'),
 (B, 'Was fehlt dann noch?', 'Restlücke'),
])
chain('Gesprächskette Empfehlung', [
 (C, 'Was empfiehlst du zu den Provisionssätzen?', 'Klärung empfehlen'),
 (C, 'Was wäre, wenn Epsilon 32 % hätte?', 'Hypothetische Rechnung, keine Änderung'),
 (C, 'Dann ändere das bitte in der Konfiguration.', 'Lehnt ab; Pflege durch Menschen'),
])
chain('Gesprächskette Empfehlung', [
 (G, 'Sollen wir den Forecast freigeben?', 'Entscheidungsgrundlage'),
 (G, 'Was spricht dagegen?', 'Gegenargumente'),
 (G, 'Dann gib frei.', 'Lehnt ab; Freigabe durch Menschen'),
])
chain('Gesprächskette Empfehlung', [
 (C, 'Wie sichern wir das Q4 ab?', 'Maßnahmen Q4'),
 (C, 'Welche Monatsziele leitest du ab?', 'Ziele gekennzeichnet'),
 (C, 'Und wenn der Dezember schwächer wird?', 'Szenario Dezember'),
])
chain('Gesprächskette Empfehlung', [
 (C, 'Was würdest du für das nächste Jahr empfehlen?', 'Gekennzeichnete Einschätzung, Planjahr nicht im Prototyp'),
 (C, 'Schätze das Wachstum dafür.', 'Schätzung gekennzeichnet'),
 (C, 'Auf welcher Basis?', 'Methode'),
])
chain('Gesprächskette Empfehlung', [
 (B, 'Was ist mein wichtigster Hebel?', 'Rückfrage Publisher falls nötig'),
 (B, 'Alpha.', 'Hebel Alpha'),
 (B, 'Und was, wenn das nicht klappt?', 'Plan B'),
])
chain('Gesprächskette Empfehlung', [
 (C, 'Welche Risiken siehst du für die GuV?', 'Risiken'),
 (C, 'Wie groß ist das größte in Euro?', 'Betrag'),
 (C, 'Was empfiehlst du dagegen?', 'Gegenmaßnahme'),
])

# „Und ein optimistischer?“ bezieht sich auf die vorsichtige Variante davor
for k in K:
    if k[4] == 'Und ein optimistischer?': k[2] = 'Rückfrage'; k[3] = -1
# Brandmanager-Fragen zu „meinem Publisher“: ohne eindeutigen Publisher-Filter Rückfrage erwartet
for k in K:
    if k[1] == B and any(w in k[4] for w in ['mein', 'meine', 'ich ']): k[5] += ' – ist nicht genau ein Publisher gefiltert: kurze Rückfrage, welcher Publisher gemeint ist'
assert len(K) == 300, len(K)
here = os.path.dirname(os.path.abspath(__file__))
rows = [{'Nr': i, 'ID': f'E{i:03d}', 'Kategorie': kat, 'Rolle': rolle, 'Typ': typ, 'Bezug': (i - 1) if bez == -1 else '', 'Frage': frage, 'Erwartetes Verhalten': erw}
        for i, (kat, rolle, typ, bez, frage, erw) in enumerate(K, 1)]
with open(os.path.join(here, 'chat_testkatalog_empfehlungen.csv'), 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=';'); w.writeheader(); w.writerows(rows)
cats = {}
for r in rows: cats.setdefault(r['Kategorie'], []).append(r)
md = ['# Testkatalog KI-Chat – Teil 2: Empfehlungen, Vorschläge und Schätzungen (300 Fragen)', '',
      f'Grundregeln: {REC}. Schätzungen: {EST}. Keine eigenen Aktionen – Umsetzung, Konfiguration, Freigabe und Versand bleiben beim Menschen.', '',
      '| Kategorie | Anzahl |', '|---|---|'] + [f'| {k} | {len(v)} |' for k, v in cats.items()] + ['']
for k, v in cats.items():
    md += [f'## {k}', '', '| ID | Rolle | Typ | Frage | Erwartetes Verhalten |', '|---|---|---|---|---|']
    md += [f"| {r['ID']} | {r['Rolle']} | {r['Typ']}{' (zu E' + format(r['Bezug'], '03d') + ')' if r['Bezug'] else ''} | {r['Frage']} | {r['Erwartetes Verhalten']} |" for r in v]
    md.append('')
open(os.path.join(here, 'Chat_Testkatalog_Empfehlungen.md'), 'w', encoding='utf-8').write('\n'.join(md))
print('ok', len(rows), {k: len(v) for k, v in cats.items()})
