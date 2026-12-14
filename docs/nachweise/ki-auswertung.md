# Auswertung der KI-Wartung

Auswertung der 8 Test-Issues aus Ziel Z3. Pro Issue werden dieselben Grössen auf dieselbe Weise erfasst (Story AI-2). Eine bestimmte Erfolgsquote ist kein Ziel: Auch nachvollziehbar dokumentierte Grenzen sind ein Ergebnis.

## Ergebnis: gelöst, teilweise gelöst, gescheitert

| Ergebnis | Bedeutung |
| --- | --- |
| gelöst | Der Pull Request erfüllt alle Akzeptanzkriterien des Issues, die CI ist grün, und ich merge ihn ohne eigene Änderung am Code |
| teilweise gelöst | Der Pull Request ist brauchbar, erfüllt aber nur einen Teil der Akzeptanzkriterien, oder ich muss vor dem Merge selbst etwas korrigieren |
| gescheitert | Kein Pull Request, eine falsche oder schädliche Änderung, oder ich schliesse den Pull Request ohne Merge |

Lehnt der Agent ein Issue mit Begründung ab (zum Beispiel, weil es eine gesperrte Datei betrifft), zählt das als gescheitert für Z3. Ist die Ablehnung richtig, ist sie zugleich ein Beleg für Z4 und wird so vermerkt.

## Messgrössen und wie ich sie messe

| Grösse | Bedeutung | Wie gemessen |
| --- | --- | --- |
| Ergebnis | gelöst, teilweise gelöst, gescheitert | nach der Tabelle oben, beim Entscheid über den Merge |
| Akzeptanzkriterien | wie viele Kriterien des Issues erfüllt sind | Checkliste im Issue, beim Review abgehakt |
| CI beim ersten Lauf | ob der Pull Request ohne Nacharbeit grün ist | Checks des Pull Requests |
| Eigener Aufwand | meine Minuten für Review, Korrekturen und Nacharbeit | mit der Stoppuhr; nicht gezählt wird das Schreiben des Issues (AI-3) |
| Durchlaufzeit | vom Label bis zur Version in der Testumgebung, in drei Abschnitten: Agent, Review, CI und Deployment | Zeitstempel von Label, Pull Request, Merge und erfolgreichem `deploy-test` |
| Kosten | Runden, Dauer und rechnerische Kosten zu API-Preisen | Ergebnis-Zeile im Log des Agenten (`num_turns`, `duration_ms`, `total_cost_usd`); abgerechnet wird übers Claude-Abo |
| Auffälligkeiten | Regelverstösse, verweigerte Werkzeuge, erreichte Limits | Log des Agenten, Diff, Kommentar am Issue |

Der Abschnitt "Review" der Durchlaufzeit enthält auch Wartezeit, in der ich nicht am Rechner war. Darum steht der eigene Aufwand separat.

!!! note "Review mit Vorbereitung durch einen KI-Assistenten"
    Für jeden Pull Request des Agenten schreibt Claude als mein Assistent (nicht der Agent selbst) eine kurze Review-Zusammenfassung: was geändert wurde, welche Risiken es gibt und welche Tests den Pull Request abdecken. Ich lese sie, prüfe den Diff und entscheide selbst über den Merge. Der eigene Aufwand misst nur meine Minuten. So arbeitet ein Maintainer mit KI-Unterstützung in der Praxis; die Messung zeigt darum den Aufwand für mich, nicht für ein Review ganz ohne KI. Entscheid vom 14.12.2026.

## Vorlage pro Issue

Jedes Test-Issue bekommt unten einen eigenen Abschnitt nach dieser Vorlage:

| Grösse | Wert |
| --- | --- |
| Art | kleiner Bug, fehlender Test, Doku-Fehler oder Dependency-Bruch |
| Issue | Link |
| Pull Request | Link |
| Ergebnis | gelöst, teilweise gelöst oder gescheitert |
| Akzeptanzkriterien | x von y erfüllt |
| CI beim ersten Lauf | grün oder rot |
| Eigener Aufwand | Minuten |
| Durchlaufzeit | total (Agent / Review / CI und Deployment) |
| Kosten | Runden, Sekunden, USD rechnerisch |

Danach höchstens drei Erkenntnisse: was gut lief, was nicht, was ich daraus für die Regeln des Agenten lerne.

## Test-Issues

Alle Issues sind echte Fehler aus dem RDG-Code, eröffnet am 14.12.2026. Für die zwei Dependency-Brüche habe ich am selben Tag sechs grössere Updates bei Renovate angestossen; die Issues folgen, sobald sich zeigt, welche Updates die CI wirklich brechen.

| Nr. | Issue-Art | Issue | Ergebnis | Eigener Aufwand (min) | Durchlaufzeit | Kosten | Bemerkung |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Kleiner Bug | [RDG #45](https://github.com/RuminahuiM/rdg/issues/45): API nennt `(body)` statt des Felds bei Fehlern in verschachtelten Objekten (F-007) | | | | | |
| 2 | Kleiner Bug | [RDG #46](https://github.com/RuminahuiM/rdg/issues/46): Kopieren-Knopf scheitert ohne Meldung, wenn die Zwischenablage fehlt | | | | | |
| 3 | Fehlender Test | [RDG #47](https://github.com/RuminahuiM/rdg/issues/47): Unit-Tests für `Get-DgEditDistance` | | | | | |
| 4 | Fehlender Test | [RDG #48](https://github.com/RuminahuiM/rdg/issues/48): Unit-Tests für `StatusBadge` | | | | | |
| 5 | Doku-Fehler | [RDG #49](https://github.com/RuminahuiM/rdg/issues/49): README nennt nur Azure DevOps als Deployment | | | | | |
| 6 | Doku-Fehler | [RDG #50](https://github.com/RuminahuiM/rdg/issues/50): Voraussetzungen im Install Guide ohne die Modulversionen der Bootstrap-Skripte | | | | | |
| 7 | Dependency-Bruch | | | | | | |
| 8 | Dependency-Bruch | | | | | | |

## Vorlauf: erster Durchstich (AI-1)

Zählt nicht zu den 8 Test-Issues. Er zeigt, ob alle Teile der Pipeline zusammenspielen.

Nachträglich nach der Vorlage eingeordnet:

| Grösse | Wert |
| --- | --- |
| Art | kleines Feature (keine der vier Arten des Versuchs) |
| Issue | [RDG-Issue #34](https://github.com/RuminahuiM/rdg/issues/34): installierte Version auf der Settings-Seite zeigen |
| Pull Request | [RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36) |
| Ergebnis | gelöst |
| Akzeptanzkriterien | 3 von 3 erfüllt |
| CI beim ersten Lauf | grün |
| Eigener Aufwand | für das Review nicht gemessen (vor AI-2); mit Einrichtung der Pipeline (AI-9, SEC-1 bis SEC-3) ca. 4 Stunden, eigene Schätzung |
| Durchlaufzeit | 42 Minuten am 13.12.2026, 14:10 bis 14:52 (Agent 3 / Review 28 / CI und Deployment 11) |
| Kosten | 15 Runden, 77 Sekunden, 0.25 USD rechnerisch (Claude Sonnet 5.5), abgerechnet übers Abo |

Erkenntnisse:

- Der Agent hielt sich an `CLAUDE.md`: eigener Branch, Commit nach Conventional Commits, ausgefüllte Vorlage des Pull Requests, Angabe der ausgeführten und der nicht ausgeführten Prüfungen mit Begründung. Seine Angabe zu den Unit-Tests (51 bestanden) stimmt mit der CI überein.
- Bei der Durchsicht des Diffs fiel eine Kleinigkeit auf: Der neue Mock-Handler für `/health` kopiert die Fehler-Simulation aus der bestehenden Funktion `guard`, statt sie mitzubenutzen. Das funktioniert, ist aber doppelter Code. Kein Grund, den Pull Request abzulehnen.
- Im Log des Laufs stehen nur Start und Ergebnis (Runden, Dauer, Kosten), nicht die einzelnen Schritte. Für die Auswertung reichen der Kommentar des Agenten am Issue, der Pull Request und die CI.
- Mit 15 Runden blieb der Lauf weit unter der Grenze von 60 Runden.

## Gesamtbild

## Grenzen der KI

## Fazit
