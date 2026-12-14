# Besprechung 2

**Datum:** geplant um den 14.12.2026; am 14.12. für diese Woche angefragt  
**Kontext:** Ende Sprint 2  
**Teilnehmende:** Dodoe Rumiñahui Mannale, Corrado Parisi (Experte Projektmanagement), Thanam Pangri (Experte DevOps)

!!! info "Vorbereitung vom 12.12.2026, Protokoll nach dem Termin (PM-9)"
    Am 14.12.2026 war noch kein Termin festgelegt. Ich habe Thanam Pangri am 14.12. um einen Termin in dieser Woche gebeten und die Vorbereitung im Teams-Kanal geteilt. PM-9 läuft darum in Sprint 3 weiter.

## 1. Vorbereitung

### 1.1 Was ist seit der letzten Besprechung erledigt?

Offen vorweg: Vom 15.11. bis 10.12. habe ich nicht am Projekt gearbeitet, länger als die eingeplanten Ferien (R-S01, im [Planning](../sprints/sprint-2/planning.md#8-anpassungen-nach-dem-planning) festgehalten). Umgesetzt habe ich den Rest am 11. und 12.12.

- **Z2, automatisches Deployment:** Nach jedem Merge auf `main` baut `deploy-test` das Paket und deployt es mit Smoke-Test in die Testumgebung (T-03). Anmeldung per OIDC ohne Secret, Settings als Variablen der GitHub-Umgebung. Ein Plan, der Ressourcen ersetzt oder löscht, stoppt vor dem Apply (T-09); ein fremder Branch wird abgewiesen (T-10).
- **Drei echte Fehler** aus den ersten Läufen direkt behoben ([Tabelle A7](../nachweise/umsetzung-details.md#erste-deployments)).
- **Release mit Freigabe:** `v0.1.0` am 13.12. erst nach meiner Freigabe veröffentlicht, mit Prüfsumme und Attestierung (T-04).
- **Z4, Sicherheitsrahmen:** Agent nur auf Label `auto-maintain` an meinen eigenen Issues (Prüfung mit Pester-Tests), eingeschränkte Werkzeuge und Pfade, Limits pro Lauf, Regeln in `CLAUDE.md`, ADR 0004 zum Betrieb über das Claude-Abo.
- **Z3, erster Lauf des Agenten:** Label auf [RDG #34](https://github.com/RuminahuiM/rdg/issues/34), nach 3 Minuten [RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36) mit Tests, CI grün, nach meinem Review gemergt und automatisch in der Testumgebung ([Tabelle 26](../projektdokumentation.md#104-ki-pipeline-z3)).
- **T-06 und T-08:** Der Agent startet nicht für das Issue eines anderen Kontos, auch nicht mit meinem Label. Einen direkten Push auf `main` lehnt er ab, und selbst ein Push von mir als Admin wird vom Ruleset abgewiesen (T-02).
- **T-05:** 6 automatische Deployments, die letzten nach den ersten Security-Updates von Renovate (seit 13.12. aktiv).
- **Doku von RDG als Website:** [ruminahuim.github.io/rdg](https://ruminahuim.github.io/rdg/), verlinkt von hier und vom Portfolio.
- **Sicherheitsfunktionen:** CodeQL, Secret Scanning, Push Protection, Dependabot-Alerts (erster Scan: 44 Alerts, die 4 im Laufzeitcode behoben).
- **Feedback aus Besprechung 1, Doku visueller (DOC-6):** Die Projektdokumentation ist etwa halb so lang. Jedes Kapitel beginnt mit "Kurz gesagt", 18 eigene Grafiken mit Produkt-Icons ersetzen die Mermaid-Diagramme, Architektur und Ablauf lassen sich anklicken. Details stehen neu unter [Umsetzung im Detail](../nachweise/umsetzung-details.md). Fachbegriffe zeigen ihre Erklärung beim Darüberfahren. PDF und Markdown funktionieren weiter. Protokoll von Besprechung 1 nachgetragen.

### 1.2 Was läuft gerade?

- Stufe 2 der Installation, Anmeldung und Testgruppen als neue Story DEP-7 in Sprint 3

### 1.3 Fragen an den Fachexperten

1. Können wir die technische Umsetzung gemeinsam anschauen (Action Item aus Besprechung 1, [PM-15](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/55))? Heute kurz, oder lieber in einem eigenen Termin?
2. Ist der Betrieb des Agenten über mein Claude-Abo statt über die API für die Arbeit in Ordnung ([ADR 0004](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0004-ai-agent-authentication.md))?
3. Der Schutz vor Replace oder Delete stoppt das Deployment, freigegeben wird mit einem Start von Hand (`allow-replace`). Reicht das, oder würden Sie dafür eine Freigabe über eine GitHub-Umgebung erwarten?

### 1.4 Fragen an den Experten Projektmanagement

1. **Unterbruch in Sprint 2:** Ich halte ihn offen in Planning, Risk Register (R-S01 eingetreten), Review und Retro fest. Passt das so?
2. **Sprint 3 vor dem Feature-Freeze am 09.01.:** Mein Vorschlag ist, die optionalen Stories (AI-6, AI-7, AI-10, SEC-5) zuerst zu streichen und die KI-Auswertung (AI-2 bis AI-5, SEC-4) zu priorisieren. Einverstanden?
3. **Offen aus Besprechung 1:** Abgabeform (Link oder eine Datei) und Definition of Done ohne Peer Review.

### 1.5 Wichtige Entscheidungen zur Diskussion

- DEP-2 aufgeteilt, Stufe 2 und Anmeldung als DEP-7 in Sprint 3
- Eigene Rechte aus der Installation von Hand bleiben als Notzugang (Projektdokumentation 10.3)
- Anmeldung im Deploy-Skript statt mit `azure/login`, weil die GitHub-Tokens nur Minuten gelten
- Release-Notes als Datei vor dem Tag, Veröffentlichung erst nach der Freigabe

### 1.6 Aktuelle Risiken

| Risiko | Score | Stand |
| --- | --- | --- |
| R-S01 Zu wenig Zeit | 9 | eingetreten in Sprint 2, Sprint 3 wird gekürzt |
| R-S02 Zu wenig Zeit für Doku und Auswertung | 6 | aktiv, die KI-Auswertung liegt ganz in Sprint 3 |
| R-K01 Der KI-Teil ist schwieriger als gedacht | 6 | aktiv; der erste Lauf hat funktioniert, die Auswertung folgt in Sprint 3 |
| R-T02 Prompt Injection, zu viele Rechte | 6 | Rahmen umgesetzt (10.5), Test SEC-4 in Sprint 3 |

### 1.7 Demo-Plan (ca. 5 Minuten)

| Schritt | Was ich zeige | Dauer |
| --- | --- | --- |
| 1 | Projektdokumentation: Abbildungen 14 und 16, Tabelle A7 | 1 min |
| 2 | Actions: grüner `deploy-test` nach einem Merge, gestoppter Lauf bei Replace | 1.5 min |
| 3 | Release `v0.1.0`: Freigabe und veröffentlichtes Release | 0.5 min |
| 4 | Agent: Label auf RDG #34, Lauf und Pull Request #36; dazu `CLAUDE.md` (was er darf) | 1.5 min |
| 5 | Board: Stand Sprint 2, Ausblick Sprint 3 | 0.5 min |

## 2. Feedback Fachexperte

## 3. Feedback Experte Projektmanagement

## 4. Action Items

| Aktion | Wer | Bis | Status | Issue |
| --- | --- | --- | --- | --- |

## 5. Nachbereitung

- [ ] Action Items im Backlog
- [ ] Erkenntnisse in der nächsten Retro
- [ ] Betroffene Dokumente angepasst
