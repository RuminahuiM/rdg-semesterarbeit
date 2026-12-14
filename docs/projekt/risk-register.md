# Risk Register

## Methodik

- **Kategorien:** Technisch (T), Termin (S), Wissen (K), Extern (E), Persönlich (P)
- **Bewertung:** Wahrscheinlichkeit und Auswirkung je Niedrig (1), Mittel (2), Hoch (3), Score = Produkt
- **Reaktion:** pro Risiko eine Massnahme (vorbeugend) und ein Plan B (wenn es eintritt)
- **Review:** in jedem Sprint Review und vor jeder Besprechung

| Wahrscheinlichkeit \ Auswirkung | Niedrig | Mittel | Hoch |
| --- | --- | --- | --- |
| **Niedrig** | 1 | 2 | 3 |
| **Mittel** | 2 | 4 | 6 |
| **Hoch** | 3 | 6 | 9 |

Ab Score 4 wird das Risiko aktiv beobachtet, ab Score 6 hat es hohe Priorität.

## Risiko-Matrix

Alle Risiken nach Wahrscheinlichkeit und Auswirkung. Rot heisst hohe Priorität (Score ab 6), gelb aktiv beobachten (Score 3 und 4), grün gering. Die Liste darunter nennt Kategorie, Score und Status.

<div class="rg-matrix" markdown>

| Auswirkung | Wahrscheinlichkeit niedrig | Wahrscheinlichkeit mittel | Wahrscheinlichkeit hoch |
| --- | --- | --- | --- |
| hoch | R-E01 Testumgebung nicht verfügbar | R-T02 Prompt Injection, R-K01 KI-Teil schwieriger als gedacht, R-S02 Zeit für die Doku | R-S01 Zu wenig Zeit (eingetreten) |
| mittel | R-E02 Kosten der KI, R-E03 Geschäftstenant | R-T03 Pipelines (eingetreten, bewältigt), R-P01 Belastung | R-T01 KI macht falsche Änderungen |
| niedrig | | | |

</div>

| ID | Risiko | Kat. | Wahrsch. | Auswirkung | Score | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R-T01 | Die KI macht falsche Änderungen | T | Hoch | Mittel | 6 | aktiv |
| R-T02 | Missbrauch über Issue-Texte (Prompt Injection) oder zu viele Rechte für den Agenten | T | Mittel | Hoch | 6 | aktiv |
| R-T03 | Die bestehenden Pipelines laufen nicht und brauchen mehr Arbeit als gedacht | T | Mittel | Mittel | 4 | eingetreten, bewältigt (11.11.2026) |
| R-K01 | Der KI-Teil ist schwieriger als gedacht | K | Mittel | Hoch | 6 | aktiv |
| R-E01 | Testumgebung oder Test-Tenant nicht rechtzeitig verfügbar | E | Niedrig | Hoch | 3 | Tenant und Abo stehen (13.11.2026), Deployment über die Pipeline läuft (12.12.2026), Stufe 2 offen (DEP-7) |
| R-E02 | Die Kosten für die KI steigen | E | Niedrig | Mittel | 2 | beobachten |
| R-E03 | RDG verändert im eigenen Geschäftstenant echte Gruppen oder Konten | E | Niedrig | Mittel | 2 | beobachten |
| R-S01 | Zu wenig Zeit, Sprints laufen über (besonders Sprint 2, Ferien 26.11. bis 06.12.) | S | Hoch | Hoch | 9 | eingetreten (Sprint 2: keine Arbeit vom 14.11. bis 10.12.) |
| R-S02 | Zu wenig Zeit für Doku und Auswertung am Schluss | S | Mittel | Hoch | 6 | aktiv |
| R-P01 | Berufliche oder private Belastung, Ausfall | P | Mittel | Mittel | 4 | aktiv |

## Details

### R-T01: Die KI macht falsche Änderungen

- **Massnahme:** Alle Änderungen laufen durch Tests und die CI-Pipeline. Ich prüfe jeden Pull Request vor dem Merge und teste jede Version vor dem Release.
- **Plan B:** Pull Request schliessen, Issue als "nicht gelöst" auswerten.

### R-T02: Prompt Injection oder zu viele Rechte

- **Massnahme:** Die Pipeline reagiert nur auf meine Issues. Der Agent bekommt nur die nötigsten Rechte, kann nicht auf `main` pushen und hat keinen Zugriff auf Azure und die Umgebungen. Ein eigener Test-Issue prüft das (Z4).
- **Zu prüfen (SEC-5):** Ein KI-Chat nimmt Anliegen entgegen und erstellt daraus ein sauberes Issue, bevor der Agent es sieht.
- **Plan B:** Pipeline sofort deaktivieren, Rechte prüfen, Vorfall dokumentieren.

### R-T03: Die bestehenden Pipelines brauchen mehr Arbeit

- **Massnahme:** CI-Pipeline als erste Story in Sprint 1. Fehler früh sichtbar machen.
- **Plan B:** Nicht nötige Prüfungen vorerst als "nicht blockierend" markieren und als Finding nachziehen.
- **Eingetreten (11.11.2026):** 4 von 6 Jobs rot, beim Engine-Job mit mehreren unabhängigen Ursachen. Die Massnahme hat gegriffen: ein PR pro Job und Diagnose-Läufe auf dem Runner. Plan B war nicht nötig, alle Jobs sind grün und bleiben blockierend.

### R-K01: Der KI-Teil ist schwieriger als gedacht

- **Massnahme:** Z1 und Z2 haben Vorrang. Der KI-Versuch ist auf vier Issue-Arten begrenzt und beginnt mit einfachen Issues.
- **Plan B:** Weniger Test-Issues, dafür sauber ausgewertet. Eine bestimmte Erfolgsquote ist kein Ziel.

### R-E01: Testumgebung oder Test-Tenant nicht verfügbar

- **Massnahme:** Test-Tenant und Azure-Abo zu Beginn von Sprint 2 einrichten.
- **Plan B:** Tests nur mit den vorhandenen Mocks, Deployment-Teil als Grenze dokumentieren.

### R-E02: Die Kosten für die KI steigen

- **Massnahme:** Agent über das bestehende Claude-Abo betreiben statt über die API (AI-9). Limit pro Durchlauf, Kosten bzw. Verbrauch pro Issue aufschreiben. Selbst gehostete Open-Source-Modelle als Alternative prüfen (AI-10).
- **Plan B:** Weniger Durchläufe, günstigeres Modell für einfache Issues.

### R-S01 und R-S02: Zu wenig Zeit

- **Massnahme:** Feature-Freeze am 09.01.2027. Doku und Auswertung laufend in jedem Sprint. 20 Prozent Reserve pro Sprint. Sprint 2 hat wegen der Ferien nur ca. 25 h planbare Zeit: Umfang im Sprint 2 Planning bewusst klein halten, die KI-Stories (SEC, AI-1) notfalls an den Anfang von Sprint 3 schieben.
- **Plan B:** Should- und Could-Stories streichen, Fokus auf die Must-Ziele.

### R-P01: Berufliche oder private Belastung

- **Massnahme:** Realistischer Arbeitsrhythmus, Puffer vor der Abgabe.
- **Plan B:** Umfang reduzieren und früh mit den Experten sprechen.

### R-E03: RDG im eigenen Geschäftstenant

- **Hintergrund:** Die Testumgebung läuft im Tenant von Rumi Designs, der auch für meine Mail genutzt wird. RDG bekommt Rechte auf den ganzen Tenant, und die Pipeline deployt automatisch.
- **Massnahme:** Im Tenant gibt es ausser mir nur erfundene Testbenutzer (`rdgtest..`). RDG-Regeln greifen nur auf Testbenutzer und Testgruppen. RDG startet read-only, read-write erst nach dem Test. Der KI-Agent hat keinen Zugriff auf die Umgebung (Z4).
- **Plan B:** RDG pausieren (Notbremse in der Web-App), betroffene Gruppen aus dem Audit Log wiederherstellen. Wächst Rumi Designs, ziehe ich die Testumgebung in einen eigenen Tenant um.

## Historie

| Datum | Änderung |
| --- | --- |
| 07.11.2026 | Risk Register aus den Risiken im Einreichungsformular aufgebaut und ergänzt |
| 08.11.2026 | R-S01 von 6 auf 9 erhöht: Ferien vom 26.11. bis 06.12. verkürzen Sprint 2 deutlich |
| 08.11.2026 | R-T02 um Idee KI-Intake-Chat ergänzt, R-E02 um Betrieb über das Abo und Open-Source-Modelle ergänzt |
| 11.11.2026 | R-T03 eingetreten und bewältigt: CI-Reparatur in 5 Pull Requests, alle Jobs grün |
| 12.11.2026 | Sprint 1 Review: R-S01 von 9 auf 6 gesenkt. Sprint 1 war früher fertig, Sprint 2 beginnt am 12.11. und bekommt zwei Arbeitstage mehr |
| 13.11.2026 | R-E01 entschärft: Testumgebung eingerichtet (DEP-1). Neues Risiko R-E03, weil die Testumgebung im eigenen Geschäftstenant läuft |
| 12.12.2026 | R-S01 eingetreten, Score 9: Vom 14.11. bis 10.12. habe ich nicht am Projekt gearbeitet, länger als die eingeplanten Ferien. Reaktion: offene Stories am 11. und 12.12. umgesetzt, Stufe 2 der Installation als DEP-7 nach Sprint 3 verschoben; Umfang von Sprint 3 wird im Planning vor dem Feature-Freeze gekürzt (optionale Stories zuerst) |
| 12.12.2026 | R-E01: Deployment in die Testumgebung über die Pipeline läuft, Stufe 2 offen (DEP-7) |
| 13.12.2026 | R-E02: erster Lauf des Agenten über das Abo, 15 Runden, rechnerisch 0.25 USD zu API-Preisen; Bewertung bleibt |
