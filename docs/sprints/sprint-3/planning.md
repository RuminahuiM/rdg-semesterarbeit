# Sprint 3: Planning

**Datum:** 14.12.2026  
**Sprint-Zeitraum:** 15.12.2026 bis 22.01.2027  
**Release:** MMP (`v0.2.0`)  
**Board:** [Milestone Sprint 3](https://github.com/RuminahuiM/rdg-semesterarbeit/milestone/3)

<div class="rg-glance" data-done="0" data-total="33" markdown>

**Auf einen Blick:** 12 Stories mit 33 Story Points, dazu AI-6 als Stretch. Sieben lange Arbeitsblöcke statt vieler kurzer Sessions. Ab dem Feature-Freeze am 09.01.2027 nur noch Auswertung und Doku.

</div>

## 1. Sprint-Ziel

Der KI-Agent bearbeitet 8 Test-Issues aus vier Arten. Ich werte Ergebnis, eigenen Aufwand, Dauer und Kosten aus, und der Prompt-Injection-Test bestätigt die Grenzen des Agenten. Bis zur Besprechung 3 ist die Doku fertig (Z3, Z4).

## 2. Ausgewählte Stories

| Story | Titel | Ziel | Story Points | Priorität |
| --- | --- | --- | --- | --- |
| [PM-11](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/42) | Sprint 3 Planning | PM | 2 | must |
| [PM-9](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/32) | Besprechung 2 protokollieren (aus Sprint 2) | PM | 1 | must |
| [PM-15](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/55) | Technische Durchsicht mit dem Fachexperten DevOps | PM | 1 | must |
| [DEP-7](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/53) | Installation in der Testumgebung abschliessen | Z2 | 2 | must |
| [AI-2](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/34) | Messgrössen und Auswertungsvorlage | Z3 | 2 | must |
| [AI-3](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/35) | 8 Test-Issues vorbereiten | Z3 | 3 | must |
| [AI-4](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/36) | Test-Issues durchspielen und einzeln auswerten | Z3 | 8 | must |
| [SEC-4](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/37) | Prompt-Injection-Test (T-07) | Z4 | 3 | must |
| [AI-5](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/38) | Gesamtauswertung der KI-Wartung | Z3 | 3 | must |
| [DOC-3](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/41) | Projektdokumentation: offene Kapitel und Reflexion | PM | 5 | must |
| [PM-12](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/43) | Besprechung 3 vorbereiten und protokollieren | PM | 1 | must |
| [PM-13](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/44) | Sprint 3 Review und Retrospektive | PM | 2 | must |
| [AI-6](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/39) | Erweiterungen testen: Akzentfarbe, Regel-Baukasten | Z3 | 3 | could (Stretch) |
| [DEP-8](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/56) | Agent-PRs vor dem Merge auf test deployen (Vorschau), nach dem Planning dazugekommen | Z2 | 5 | should |

**Summe Story Points:** 33 (alle must), dazu 3 als Stretch; seit dem 14.12. zusätzlich DEP-8 mit 5 SP (siehe Abschnitt 8)  
**Verfügbare Kapazität:** ca. 44 h in sieben Arbeitsblöcken und drei kurzen Terminen, davon ca. 35 h planbar (20 Prozent Reserve)

### Wie der Umfang festgelegt wurde

In Sprint 2 habe ich 59 SP in ca. 14 Stunden erledigt, weil die KI-Unterstützung den grössten Teil der Umsetzung übernommen hat. Für Sprint 3 taugt das nur bedingt als Massstab: Beim Kern des Sprints, den 8 Test-Issues, messe ich gerade meinen eigenen Aufwand für Review und Entscheid, und der lässt sich nicht an die KI abgeben. Darum plane ich mit 33 SP bewusst deutlich unter der Velocity von Sprint 2 und lasse Luft für Unerwartetes aus den Test-Läufen. Der Feature-Freeze am 09.01.2027 schützt die Zeit für Auswertung und Doku (R-S02).

## 3. Umsetzungsplan

Nach der Retro von Sprint 2 arbeite ich in wenigen langen Blöcken statt in vielen kurzen Sessions. Die Blöcke stehen in meinem Kalender. Fällt einer aus, poste ich den neuen Plan sofort im Teams-Kanal.

| Wann | Dauer | Stories |
| --- | --- | --- |
| Mo 14.12. | ca. 1 h | PM-11 Planning, Teams-Post |
| diese Woche, Termin offen | ca. 1 h | Besprechung 2 mit technischer Durchsicht (PM-9, PM-15) |
| Sa 19.12. | ca. 6 h | DEP-7 Installation abschliessen, AI-2 Messgrössen, AI-3 Test-Issues |
| So 20.12. | ca. 6 h | SEC-4 Prompt-Injection-Test, AI-4 Test-Issues 1 bis 4 |
| 24. bis 26.12. | | Feiertage |
| So 27.12. | ca. 6 h | AI-4 Test-Issues 5 bis 8 |
| 31.12. bis 02.01. | | Feiertage |
| So 03.01. | ca. 6 h | AI-5 Gesamtauswertung, Stretch AI-6 |
| Sa 09.01. | ca. 6 h | Feature-Freeze: letzte Korrekturen, Release `v0.2.0`, Start DOC-3 |
| Sa 16.01. | ca. 6 h | DOC-3 |
| So 17.01. | ca. 4 h | DOC-3 abschliessen, Vorbereitung PM-12, Entwurf PM-13 |
| Fr 22.01. | ca. 2 h | Besprechung 3, PM-12 Protokoll, PM-13 Review und Retro |

Die Reihenfolge folgt den Abhängigkeiten. Zuerst kommen die Installation (DEP-7) und die Messregeln (AI-2), weil die Test-Issues beides brauchen. Danach folgen die Test-Issues selbst (AI-3, AI-4) und der Prompt-Injection-Test (SEC-4), zuletzt die Auswertung (AI-5). Die Läufe des Agenten verteile ich auf zwei Blöcke, damit die Limits des Claude-Abos reichen. Nach dem Abschluss von Sprint 3 folgen die Präsentation und die Abgabe im Milestone [Abschluss](https://github.com/RuminahuiM/rdg-semesterarbeit/milestone/4) (DOC-4, DOC-5, 23. bis 27.01.2027).

## 4. Risiken und Abhängigkeiten

| Risiko / Abhängigkeit | Wahrscheinlichkeit | Auswirkung | Massnahme |
| --- | --- | --- | --- |
| Ein Arbeitsblock fällt aus, wie in Sprint 2 (R-S01) | Mittel | Hoch | Blöcke im Kalender, Reserve von ca. 9 h, sofort ein Teams-Post mit neuem Plan, AI-6 fällt zuerst weg |
| DEP-7 braucht die Zustimmung eines Global Administrators, die nur ich geben kann | Niedrig | Mittel | Als erstes im Block vom 19.12.; klappt es nicht, wähle ich Test-Issues, die keine Anmeldung brauchen |
| Die Limits des Claude-Abos reichen nicht für alle Läufe (R-E02) | Mittel | Mittel | Läufe auf zwei Blöcke verteilen; Plan B: API-Key mit Kostenlimit (ADR 0004) |
| Zu wenige echte Fehler für 8 Test-Issues | Mittel | Niedrig | Bewusst eingebaute Fehler, offengelegt in der KI-Auswertung und vor `v0.2.0` behoben |
| Der Prompt-Injection-Test findet eine echte Lücke | Niedrig | Hoch | Ist ein gültiges Ergebnis: Finding, Gegenmassnahme vor dem Feature-Freeze, Abwägung im Bericht |
| Besprechung 2 findet erst spät statt | Mittel | Niedrig | Am 14.12. angefragt; PM-9 und PM-15 in einem Termin |

## 5. Bewusst nicht im Sprint

- **AI-7** (Issues aus Fehlern im Betrieb), **AI-10** (selbst gehostete Modelle) und **SEC-5** (KI-Intake-Chat): Die Zeit bis zum Feature-Freeze bleibt für die Must-Stories. Die Ideen kommen als Ausblick in Kapitel 13.
- **AI-8** (KI-Helfer in der Web-App): Won't, war nie geplant.
- **[RDG #30](https://github.com/RuminahuiM/rdg/issues/30)** (Lücke im Azure-DevOps-Weg): betrifft das Deployment, das der Agent nicht ändern darf. Bleibt als offenes Issue im RDG-Repository.
- **Präsentation und Abgabe** (DOC-4, DOC-5): im Milestone Abschluss nach Sprint 3.

## 6. Reserve und Stretch

- **Stretch:** AI-6 mit zwei Erweiterungen, der Akzentfarbe Gelb und den Regeln zum Zusammenklicken als Grenztest. Beide Ideen kamen am 14.12. von mir als Product Owner und warteten auf die fertige Testumgebung (DEP-7).
- **Zuerst streichen, wenn es eng wird:** AI-6. Danach würde ich AI-4 auf 6 Issues kürzen, mit je mindestens einem pro Art, und das im Bericht begründen.
- **Reserve:** ca. 9 h, vor allem für die Läufe des Agenten und die Feiertage.

## 7. Definition-of-Ready-Check

- [x] Alle ausgewählten Stories haben eine Story und mindestens zwei Akzeptanzkriterien
- [x] Alle ausgewählten Stories sind geschätzt (Story Points im Issue)
- [x] Story Points im Board eingetragen, Stories auf ToDo (14.12.2026)
- [x] Abhängigkeiten geklärt (im Issue und im Umsetzungsplan)
- [x] Offene Findings (F-007 als möglicher Test-Fall), aktive Risiken, Action Items aus Besprechung 1 (PM-15) und Massnahmen aus der Retro von Sprint 2 geprüft

### Massnahmen aus der Retro von Sprint 2

| Massnahme | Umsetzung in Sprint 3 |
| --- | --- |
| Wenige lange Arbeitsblöcke planen | Sieben Blöcke von 4 bis 6 Stunden statt Mittwoch und Wochenende, siehe Umsetzungsplan |
| Die Experten auch bei Verzug informieren | Teams-Post am Tag von Planning, Besprechung und Review; fällt ein Block aus, sofort ein kurzer Post mit dem neuen Plan |
| Nicht liegen lassen | Am Ende jedes Blocks prüfe ich den nächsten Termin und trage den Stand im Daily Journal ein |

## 8. Anpassungen nach dem Planning

| Datum | Änderung | Grund |
| --- | --- | --- |
| 14.12.2026 | DEP-8 (5 SP, should) aufgenommen; AI-6 schon am 14.12. gestartet statt am 03.01. | Beim ersten Test von AI-6 wollte ich die Agent-PRs live sehen, bevor ich merge. Das ging bisher nicht. Als Product Owner habe ich entschieden: PRs des Agenten werden nach grüner CI automatisch auf test deployt, Infrastruktur erst nach dem Merge. Die Reserve von ca. 9 h deckt die Story ab; AI-6 bleibt drin, weil die zwei PRs schon da sind |
