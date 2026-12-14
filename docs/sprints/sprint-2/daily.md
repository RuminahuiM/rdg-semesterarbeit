# Sprint 2: Daily Journal

**Sprint-Zeitraum:** 12.11.2026 bis 14.12.2026  
**Release:** MLP  
**Board:** [Milestone Sprint 2](https://github.com/RuminahuiM/rdg-semesterarbeit/milestone/2)

Ein Eintrag pro Arbeitstag, höchstens drei Sätze. Die Einträge ab 13.11. habe ich am 14.12. nachgetragen, aus Commits und Pull Requests; die Stunden sind darum geschätzt (Total ca. 14 h, Retro).

## Einträge

### Do 12.11.2026 (ca. 1 h)

Sprint 2 geplant: Sprint-Ziel festgelegt, alle 18 Stories nach der Definition of Ready ausdefiniert und geschätzt (54 SP), Umsetzungsplan um die Ferien herum gebaut. Dabei entschieden, dass das Release das in der Testumgebung geprüfte Paket veröffentlicht, statt neu zu bauen, und dass die Prüfung des KI-Auslösers zusätzlich automatisch getestet wird.

### Fr 13.11.2026 (ca. 2.5 h)

Testumgebung im Tenant von Rumi Designs eingerichtet: Exchange-Lizenz, Azure-Abo mit Budget-Alarm und 15 Testbenutzer, Kosten und Entscheid für den Tenant dokumentiert (DEP-1). Installation Stufe 1 gestartet; die Testdaten-Skripte meldeten abgelehnte Einladungen als Erfolg, und West Europe nimmt keine neuen Kunden mehr an, beides behoben (RDG-PR #21, #22). Planning nach Prüfung der Akzeptanzkriterien angepasst (DEP-6 vor DEP-4).

### Sa 14.11.2026 (ca. 0.5 h)

Das Apply der Installation brach während einer Störung bei Microsoft beim Key Vault ab, `prevent_destroy` verhinderte ein Ersetzen. Den Ausweg im Install Guide beschrieben (RDG-PR #24, gemergt am 11.12.). Danach keine Arbeit am Projekt bis 10.12., länger als die eingeplanten Ferien (R-S01).

### Fr 11.12.2026 (ca. 0.5 h)

Wiedereinstieg: offene Stories gesichtet und die Umsetzung bis zum Sprint-Ende geplant. Branches für Deployment per OIDC, KI-Agent, CodeQL und das Sicherheitsupdate von react-router vorbereitet.

### Sa 12.12.2026 (ca. 3.5 h)

Deployment nach jedem Merge mit OIDC und Settings aus der GitHub-Umgebung umgesetzt (DEP-3, DEP-4, DEP-6), CodeQL aktiviert (CI-6), Gate für den KI-Agenten gemergt (SEC-1). Bis zum ersten grünen Deployment fünf Anläufe, drei Fehler aus der echten Umgebung behoben. Protokoll von Besprechung 1 (PM-14), Vorbereitung von Besprechung 2 (PM-9) und Review-Entwurf (PM-10) geschrieben.

### So 13.12.2026 (ca. 4.5 h)

Release `v0.1.0` nach meiner Freigabe veröffentlicht (DEP-5, T-04). KI-Agent über das Claude-Abo angebunden (AI-9), erster Durchlauf mit RDG-Issue #34 in 42 Minuten bis in die Testumgebung (AI-1), T-06 und T-08 bestanden. RDG-Doku auf GitHub Pages (DOC-1), Kapitel 1 bis 3 fertig (DOC-2), T-05 bestanden.

### Mo 14.12.2026 (ca. 1.5 h)

T-02 belegt, SEC-2 und AI-1 abgenommen. Doku nach dem Feedback aus Besprechung 1 umgebaut: halb so lang, eigene Grafiken (DOC-6). Review und Retro abgeschlossen, Sprint-Abschluss im Teams-Kanal gepostet und Thanam Pangri um einen Termin für Besprechung 2 in dieser Woche gebeten.

## Zeiterfassung pro Story

| Story | Story Points | Schätzung (h) | Tatsächlich (h) | Notiz |
| --- | --- | --- | --- | --- |
| [PM-8](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/31) | 2 | 2 | 1.0 | Done: Planning, DoR, Board; kein eigener Teams-Post (Ankündigung im Post zu Sprint 1) |
| [PM-14](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/52) | 1 | 1 | 0.25 | Protokoll und Action Items, Teams-Post am 14.12. |
| [DEP-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/19) | 3 | 3 | 1.5 | Tenant, Abo, Budget, Testbenutzer |
| [DEP-2](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/20) | 3 | 3 | 1.5 | Installation Stufe 1; Stufe 2 als DEP-7 nach Sprint 3 |
| [DEP-3](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/21) | 3 | 3 | 0.5 | Login per OIDC |
| [DEP-6](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/24) | 2 | 2 | 0.5 | Settings in der GitHub-Umgebung |
| [DEP-4](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/22) | 8 | 15 | 1.0 | deploy-test, fünf Anläufe |
| [DEP-5](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/23) | 5 | 7 | 0.5 | Release `v0.1.0` |
| [CI-6](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/49) | 2 | 2 | 0.25 | CodeQL, Push Protection |
| [AI-9](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/48) | 3 | 3 | 0.5 | Token über das Abo |
| [SEC-3](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/27) | 2 | 2 | 0.5 | `CLAUDE.md` |
| [SEC-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/25) | 3 | 3 | 0.5 | Gate-Job, T-06 |
| [SEC-2](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/26) | 3 | 3 | 0.5 | Rechte und Grenzen |
| [AI-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/28) | 3 | 3 | 2.0 | Erster Durchlauf; mit AI-9 und SEC-1 bis SEC-3 ca. 4 h |
| [DOC-1](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/29) | 3 | 3 | 0.25 | RDG-Doku auf GitHub Pages |
| [DOC-2](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/30) | 3 | 3 | 1.0 | Kapitel 1 bis 3 |
| [DOC-6](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/54) | 8 | 15 | 1.0 | Doku visueller |
| [PM-9](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/32) | 1 | 1 | 0.25 | Vorbereitung; Termin und Protokoll in Sprint 3 |
| [PM-10](https://github.com/RuminahuiM/rdg-semesterarbeit/issues/33) | 2 | 2 | 0.5 | Review und Retro |
| **Total** | **60** | **76** | **14.0** | erledigt 59 SP mit 75 h Schätzung |
