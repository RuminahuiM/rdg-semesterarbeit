# Auswertung der KI-Wartung

Auswertung der 8 Test-Issues aus Ziel Z3. Pro Issue werden dieselben Grössen erfasst. Eine bestimmte Erfolgsquote ist kein Ziel: Auch nachvollziehbar dokumentierte Grenzen sind ein Ergebnis.

!!! info "Folgt in Sprint 3"
    Die Messgrössen und die Definition von "gelöst", "teilweise gelöst" und "gescheitert" werden in Story AI-2 festgelegt.

## Messgrössen

| Grösse | Bedeutung |
| --- | --- |
| Ergebnis | gelöst, teilweise gelöst, gescheitert |
| Eigener Aufwand | Minuten für Review, Korrekturen und Nacharbeit |
| Durchlaufzeit | vom Issue bis zur Version in der Testumgebung |
| Kosten | Kosten der KI pro Durchlauf |

## Test-Issues

| Nr. | Issue-Art | Issue | Ergebnis | Eigener Aufwand (min) | Durchlaufzeit | Kosten | Bemerkung |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Kleiner Bug | | | | | | |
| 2 | Kleiner Bug | | | | | | |
| 3 | Fehlender Test | | | | | | |
| 4 | Fehlender Test | | | | | | |
| 5 | Doku-Fehler | | | | | | |
| 6 | Doku-Fehler | | | | | | |
| 7 | Dependency-Bruch | | | | | | |
| 8 | Dependency-Bruch | | | | | | |

## Vorlauf: erster Durchstich (AI-1)

Zählt nicht zu den 8 Test-Issues. Er zeigt, ob alle Teile der Pipeline zusammenspielen.

| Grösse | Wert |
| --- | --- |
| Issue | [RDG-Issue #34](https://github.com/RuminahuiM/rdg/issues/34): installierte Version auf der Settings-Seite zeigen (kleines Feature) |
| Ergebnis | gelöst: [RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36), CI grün, nach Review gemergt, in der Testumgebung |
| Eigener Aufwand | ca. 4 Stunden für Einrichtung und ersten Durchlauf (AI-9, SEC-1 bis SEC-3, AI-1), eigene Schätzung |
| Durchlaufzeit | 42 Minuten (13.12.2026, 14:10 bis 14:52): Agent bis Pull Request 3, Review und Entscheid 28, CI und Deployment 11 |
| Kosten | über das Abo abgerechnet; rechnerisch 0.25 USD zu API-Preisen (15 Runden, 77 Sekunden, Claude Sonnet 5.5) |

Erkenntnisse:

- Der Agent hielt sich an `CLAUDE.md`: eigener Branch, Commit nach Conventional Commits, ausgefüllte Vorlage des Pull Requests, Angabe der ausgeführten und der nicht ausgeführten Prüfungen mit Begründung. Seine Angabe zu den Unit-Tests (51 bestanden) stimmt mit der CI überein.
- Bei der Durchsicht des Diffs fiel eine Kleinigkeit auf: Der neue Mock-Handler für `/health` kopiert die Fehler-Simulation aus der bestehenden Funktion `guard`, statt sie mitzubenutzen. Das funktioniert, ist aber doppelter Code. Kein Grund, den Pull Request abzulehnen.
- Im Log des Laufs stehen nur Start und Ergebnis (Runden, Dauer, Kosten), nicht die einzelnen Schritte. Für die Auswertung reichen der Kommentar des Agenten am Issue, der Pull Request und die CI.
- Mit 15 Runden blieb der Lauf weit unter der Grenze von 60 Runden.

## Gesamtbild

## Grenzen der KI

## Fazit
