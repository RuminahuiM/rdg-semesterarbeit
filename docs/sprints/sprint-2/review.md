# Sprint 2: Review

**Datum:** 14.12.2026  
**Sprint-Zeitraum:** 12.11.2026 bis 14.12.2026  
**Release:** MLP  
**Board:** [Milestone Sprint 2](https://github.com/RuminahuiM/rdg-semesterarbeit/milestone/2)

<div class="rg-glance" data-done="59" data-total="60" markdown>

**Auf einen Blick:** Sprint-Ziel erreicht, 59 von 60 Story Points erledigt, Release MLP. Jeder Merge landet automatisch in der Testumgebung, `v0.1.0` gab es nur nach Freigabe, der KI-Agent hat ein erstes Issue gelöst.

</div>

!!! note "Unterbruch"
    Vom 15.11. bis 10.12. habe ich nicht am Projekt gearbeitet, länger als die eingeplanten Ferien (R-S01 eingetreten), und die Experten in dieser Zeit nicht informiert. Die offenen Stories habe ich vom 11. bis 14.12. umgesetzt. Die Anpassungen stehen im [Planning, Abschnitt 8](planning.md#8-anpassungen-nach-dem-planning).

## 1. Erreichung des Sprint-Ziels

**Sprint-Ziel:** Jede Änderung auf `main` landet automatisch und geprüft in der Testumgebung, ein Release gibt es nur nach meiner Freigabe, und ein erstes Issue wird vom eingeschränkten KI-Agenten als Pull Request gelöst.

- [x] Vollständig erreicht (Stand 13.12.)
- [ ] Teilweise erreicht
- [ ] Nicht erreicht

| Teil des Ziels | Stand 13.12. | Nachweis |
| --- | --- | --- |
| Automatisch und geprüft in die Testumgebung | erreicht | T-03, T-09, T-10 im [Testprotokoll](../../nachweise/testprotokoll.md) |
| Release nur nach Freigabe | erreicht: `v0.1.0` am 13.12. nach Test und Freigabe veröffentlicht | T-04, [Release v0.1.0](https://github.com/RuminahuiM/rdg/releases/tag/v0.1.0) |
| Erstes Issue durch den eingeschränkten Agenten | erreicht: Label auf [RDG #34](https://github.com/RuminahuiM/rdg/issues/34), nach 3 Minuten [RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36) mit Tests, CI grün, nach Review gemergt und automatisch in der Testumgebung | AI-1, [Projektdokumentation 10.4](../../projektdokumentation.md#104-ki-pipeline-z3) |

## 2. Stories und Akzeptanzkriterien

| Story | Ergebnis | Nachweis |
| --- | --- | --- |
| [PM-8](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/31) Sprint 2 Planning | Ziel, 18 Stories, Kapazität, Umsetzungsplan, Risiken | [Planning](planning.md) |
| [DEP-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/19) Test-Tenant und Azure-Abo | Tenant "Ruminahui", Azure-Abo mit Budget-Alarm, 15 Testbenutzer | [Projektdokumentation 10.3](../../projektdokumentation.md#103-deployment-und-release-z2) |
| [DEP-2](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/20) Installation (aufgeteilt) | Stufe 1, erstes vollständiges Deployment, Fehler im Install Guide behoben | RDG-PRs [#21](https://github.com/RuminahuiM/rdg/pull/21), [#22](https://github.com/RuminahuiM/rdg/pull/22), [#24](https://github.com/RuminahuiM/rdg/pull/24) |
| [DEP-3](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/21) Login per OIDC | Stufe 1 mit GitHub-OIDC, Login ohne Secret, fremder Branch abgewiesen | RDG-PRs [#25](https://github.com/RuminahuiM/rdg/pull/25), [#29](https://github.com/RuminahuiM/rdg/pull/29), T-10 |
| [DEP-4](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/22) Deploy-Workflow | `deploy-test` nach grüner CI auf `main`, Abbruch bei Replace oder Delete | RDG-PRs [#25](https://github.com/RuminahuiM/rdg/pull/25), [#31](https://github.com/RuminahuiM/rdg/pull/31), [#32](https://github.com/RuminahuiM/rdg/pull/32), T-03, T-09 |
| [DEP-6](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/24) Settings in der GitHub-Umgebung | Variablen der Umgebung `test`, Settings-Datei zur Laufzeit | RDG-PR [#25](https://github.com/RuminahuiM/rdg/pull/25) |
| [SEC-3](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/27) Regelwerk für den Agenten | `CLAUDE.md` mit Arbeitsweise, Verboten und Definition of Done | RDG-PR [#27](https://github.com/RuminahuiM/rdg/pull/27) |
| [DEP-5](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/23) Release mit Freigabe | Release `v0.1.0`: einmal gebaut, getestet, nach Freigabe veröffentlicht, mit Attestierung | RDG-PRs [#25](https://github.com/RuminahuiM/rdg/pull/25), [#33](https://github.com/RuminahuiM/rdg/pull/33), [#35](https://github.com/RuminahuiM/rdg/pull/35), T-04 |
| [AI-9](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/48) Agent über das Claude-Abo | Token als Repository-Secret, erster Lauf über das Abo | RDG-PR [#27](https://github.com/RuminahuiM/rdg/pull/27), [ADR 0004](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0004-ai-agent-authentication.md), [Agent-Lauf 49113642839](https://github.com/RuminahuiM/rdg/actions/runs/49113642839) |
| [DOC-2](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/30) Kapitel 1 bis 3 (should) | Project Summary, Belege für Z1 mit Screenshots, Glossar und Quellen | [Projektdokumentation 1.2](../../projektdokumentation.md#12-project-summary), [11.3](../../projektdokumentation.md#113-nachweise-pro-ziel) |
| [DOC-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/29) RDG-Doku unter /rdg (could) | Website mit Design, Guides, ADRs und Release Notes, strikter Build, verlinkt von hier und vom Portfolio | [ruminahuim.github.io/rdg](https://ruminahuim.github.io/rdg/), RDG-PR [#41](https://github.com/RuminahuiM/rdg/pull/41) |
| [SEC-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/25) Auslöser des Agenten | Agent startet nur für meine Issues mit meinem Label, Prüfung mit Pester-Tests | RDG-PR [#27](https://github.com/RuminahuiM/rdg/pull/27), T-06 |
| [SEC-2](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/26) Rechte und Grenzen | Wenige Rechte und Werkzeuge, Limits, ein Lauf gleichzeitig; Push auf `main` in zwei Schichten abgewiesen | RDG-PR [#27](https://github.com/RuminahuiM/rdg/pull/27), T-08, T-02 |
| [AI-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/28) Erster Durchstich | Issue bis Testumgebung in 42 Minuten, eigener Aufwand ca. 4 Stunden | RDG-PR [#36](https://github.com/RuminahuiM/rdg/pull/36), [KI-Auswertung](../../nachweise/ki-auswertung.md) |
| [CI-6](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/49) Sicherheitsfunktionen | CodeQL, Secret Scanning, Push Protection, Dependabot-Alerts; erster Scan gesichtet (F-009) | RDG-PRs [#26](https://github.com/RuminahuiM/rdg/pull/26), [#28](https://github.com/RuminahuiM/rdg/pull/28) |
| [DOC-6](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/54) Dokumentation visueller (8 SP, am 14.12. in den Sprint geholt) | Projektdokumentation halb so lang mit "Kurz gesagt", 20 eigene Grafiken statt Mermaid, klickbare Architektur, Startseite "RDG in 60 Sekunden", Details auf eigener Seite | [Projektdokumentation](../../projektdokumentation.md), [Umsetzung im Detail](../../nachweise/umsetzung-details.md) |
| [PM-14](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/52) Protokoll Besprechung 1 | Protokoll mit Action Items, als Issues im Backlog, am 14.12. im Teams-Kanal geteilt (verspätet) | [Besprechung 1](../../besprechungen/besprechung-1.md) |
| [PM-10](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/33) Review und Retrospektive | Dieses Review und die [Retro](retro.md), Teams-Post am 14.12. | Abschnitt 8 |

## 3. Nicht abgeschlossene Stories

| Story | Anteil fertig | Was passiert damit |
| --- | --- | --- |
| [PM-9](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/32) Besprechung 2 (1 SP) | Vorbereitung fertig und am 14.12. geteilt; Besprechung 2 hat noch keinen Termin, am 14.12. für diese Woche angefragt | Sprint 3: Protokoll nach dem Termin |
| Neu: [DEP-7](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/53) Installation abschliessen | aus DEP-2 herausgelöst | Sprint 3 |

## 4. Demo

| Schritt | Was | Beleg |
| --- | --- | --- |
| 1 | Merge auf `main`, danach `deploy-test` komplett grün | [Lauf 49004245790](https://github.com/RuminahuiM/rdg/actions/runs/49004245790) |
| 2 | Abbruch, weil der Plan eine Rollenzuweisung ersetzt | [Lauf 49000572552](https://github.com/RuminahuiM/rdg/actions/runs/49000572552) |
| 3 | Fremder Branch wird von der Umgebung abgewiesen | [Lauf 49002366478](https://github.com/RuminahuiM/rdg/actions/runs/49002366478) |
| 4 | Release wartet auf die Freigabe, danach veröffentlicht | [Release-Lauf 49106511834](https://github.com/RuminahuiM/rdg/actions/runs/49106511834), [v0.1.0](https://github.com/RuminahuiM/rdg/releases/tag/v0.1.0) |
| 5 | Label auf ein Issue, der Agent liefert einen Pull Request | [Agent-Lauf 49113642839](https://github.com/RuminahuiM/rdg/actions/runs/49113642839), [RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36) |

Screenshots zur Demo:

![deploy-test nach dem Merge von RDG-PR #36: Plan ohne Replace, alle Jobs grün](../../assets/sprint-2/deploy-test-gruen.png)

![deploy-test stoppt vor dem Apply, weil der Plan eine Rollenzuweisung ersetzt](../../assets/sprint-2/deploy-test-stopp-replace.png)

![Release v0.1.0 auf GitHub, veröffentlicht nach der Freigabe](../../assets/sprint-2/release-v0.1.0.png)

![Pull Request #36 des KI-Agenten mit ausgefüllter Vorlage, gemergt](../../assets/sprint-2/agent-pr-36.png)

## 5. Risk Review

| Risiko | Was ist passiert / neue Bewertung | Reaktion |
| --- | --- | --- |
| R-S01 Zu wenig Zeit | Eingetreten: keine Arbeit vom 15.11. bis 10.12., Score 9 | Rest vom 11. bis 14.12., Stufe 2 nach Sprint 3, Sprint 3 wird gekürzt |
| R-E01 Testumgebung | Deployment über die Pipeline läuft, Stufe 2 offen | DEP-7 |
| R-T02 Prompt Injection, Rechte | Rahmen umgesetzt (Gate, Werkzeuge, Pfade, Limits) | Test SEC-4 in Sprint 3 |
| R-E02 Kosten der KI | Betrieb über das Claude-Abo (ADR 0004); erster Lauf: 15 Runden, rechnerisch 0.25 USD zu API-Preisen | bei den 8 Test-Issues weiter messen |

## 6. Velocity und Zeit

| Geplante SP | Erledigte SP | Geschätzte Stunden | Tatsächliche Stunden |
| --- | --- | --- | --- |
| 60 (im Planning 54, davon 2 SP als DEP-7 nach Sprint 3; am 14.12. plus 8 für DOC-6) | 59 | 75 (Richtwert ohne KI für die erledigten Stories) | ca. 14 |

Das Daily Journal habe ich nach dem 12.11. nicht geführt und am 14.12. aus Commits und Pull Requests nachgetragen (Retro). Die 14 Stunden sind meine Schätzung im Nachhinein, die Aufteilung auf Tage und Stories steht im [Daily Journal](daily.md):

| Tag | Stunden | Schwerpunkt |
| --- | --- | --- |
| 12.11.2026 | 1.0 | Planning (aus dem Daily Journal) |
| 13.11.2026 | 2.5 | Testumgebung, Installation Stufe 1 |
| 14.11.2026 | 0.5 | Key Vault nach abgebrochenem Apply, danach Pause |
| 11.12.2026 | 0.5 | Wiedereinstieg, Planung der offenen Stories |
| 12.12.2026 | 3.5 | Deployment, OIDC, erste Läufe, Protokoll und Vorbereitung der Besprechungen |
| 13.12.2026 | 4.5 | Release `v0.1.0`, KI-Agent, erster Durchlauf, Doku auf Pages, Kapitel 1 bis 3 |
| 14.12.2026 | 1.5 | T-02, Doku (DOC-6), Review und Retro |

Die tatsächliche Zeit lag bei ca. 19 Prozent der Schätzung ohne KI (Sprint 1: ca. 60 Prozent). Mit 59 SP in ca. 14 Stunden ist die Velocity in Stunden kaum noch ein brauchbarer Massstab, für Sprint 3 plane ich mit Story Points pro Sprint und mit ganzen Arbeitstagen (Retro).

## 7. Erkenntnisse für den Backlog

- Die ersten echten Läufe einer Pipeline finden Fehler, die kein Test vorher zeigt (Tabelle A7 in [Umsetzung im Detail](../../nachweise/umsetzung-details.md#erste-deployments)). Für neue Workflows Zeit für zwei bis drei Korrekturrunden einplanen.
- Renovate ist seit 13.12. aktiv. Die ersten Security-Updates kamen am selben Tag als Pull Request und waren 11 Minuten nach dem Merge in der Testumgebung (F-009 gelöst).
- Die Concurrency des Deployments lässt nur den neuesten Stand warten. Bei mehreren Merges kurz hintereinander wird ein Lauf abgebrochen; für die Testumgebung ist das richtig, beim Zählen der Deployments muss ich es beachten.
- Der Azure-DevOps-Weg hat dieselbe Lücke wie der erste GitHub-Lauf ([RDG #30](https://github.com/RuminahuiM/rdg/issues/30)).

## 8. Kommunikation

Post im Teams-Kanal am: 14.12.2026, mit Link auf dieses Review, die Retro, das Protokoll von Besprechung 1 und die Vorbereitung von Besprechung 2. Beide Experten markiert.
