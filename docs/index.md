# RDG als DevOps-Projekt mit KI-Wartung

| | |
| :--- | :--- |
| Titel der Semesterarbeit | RDG als DevOps-Projekt mit KI-Wartung: Eine Pipeline, die GitHub-Issues selbst löst |
| Name | Dodoe Rumiñahui Mannale |
| Studiengang | Dipl. Informatiker/in HF, ITCNE25, TBZ |
| Semester / Abgabe | Semester 4 / 27.01.2027 |
| Themenfelder | Projektmanagement, DevOps |

Diese Seite ist die Dokumentation meiner 4. Semesterarbeit. Sie wird laufend nachgeführt und zeigt jederzeit den aktuellen Stand.

<!-- export:skip -->
<p class="button-row">
<a class="md-button md-button--primary" href="downloads/rdg-semesterarbeit-gesamtdokument.pdf" download>Gesamtdokument als PDF</a>
<a class="md-button" href="downloads/rdg-semesterarbeit-gesamtdokument.md" download>Gesamtdokument als Markdown</a>
</p>

Beide Dateien enthalten alle Seiten dieser Dokumentation in einem Dokument und werden bei jeder Änderung automatisch neu erzeugt. Eine Ansicht im Browser gibt es unter [Gesamtdokument](gesamtdokument.md).
<!-- /export:skip -->

## Worum geht es?

RDG (Real Dynamic Groups) ist ein Tool, das ich bei meiner Arbeit gebaut habe. Es pflegt Gruppen in Microsoft 365 nach Regeln und schreibt das Resultat als normale Mitgliederliste in die Gruppe. So funktionieren die Gruppen auch dort, wo Microsoft dynamische Gruppen ablehnt.

In dieser Arbeit mache ich aus RDG ein sauberes DevOps-Projekt: mit Tests, automatischem Deployment in eine Testumgebung und einer Release-Freigabe von Hand. Danach probiere ich aus, wie gut ein KI-Agent bei der Wartung helfen kann, und werte das aus.

## Ziele

| Ziel | Kurz | Umfang |
| --- | --- | --- |
| Z1 | Sauberes DevOps-Projekt: Repo, Branch-Schutz, CI-Pipeline, Kanban-Board | Must |
| Z2 | Automatisches Deployment in die Testumgebung und Release-Freigabe von Hand | Must |
| Z3 | KI-Wartung als Versuch mit 8 Test-Issues und Auswertung | Must (Durchführung und Auswertung) |
| Z4 | Die KI bleibt eingeschränkt (nur Pull Requests, keine Rechte auf Umgebungen) | Must |

Details im [Einreichungsformular](projekt/einreichungsformular.md).

## Aktueller Stand

| | |
| :--- | :--- |
| Aktueller Sprint | Sprint 2 (12.11. bis 14.12.2026), Sprint-Ziel erreicht; Sprint 1 abgeschlossen am 12.11. |
| Nächste Besprechung | Besprechung 2 am 14.12.2026 ([Vorbereitung](besprechungen/besprechung-2.md)), danach Besprechung 3 am 22.01.2027 |
| Feature-Freeze | 09.01.2027 |

## Links

| Was | Wo |
| --- | --- |
| Produkt-Repository (RDG, Open Source) | [github.com/RuminahuiM/rdg](https://github.com/RuminahuiM/rdg) |
| Doku von RDG als Website (Design, Guides, ADRs, englisch) | [ruminahuim.github.io/rdg](https://ruminahuim.github.io/rdg/) |
| Repository dieser Dokumentation | [github.com/RuminahuiM/rdg-semesterarbeit](https://github.com/RuminahuiM/rdg-semesterarbeit) |
| Kanban-Board (GitHub Projects) | [RDG Semesterarbeit 4](https://github.com/users/RuminahuiM/projects/1) |

## Aufbau dieser Dokumentation

| Bereich | Inhalt |
| --- | --- |
| [Projektdokumentation](projektdokumentation.md) | Der Schlussbericht mit Teil A Projektmanagement und Teil B fachliche Umsetzung. Wird laufend ergänzt |
| [Projekt](projekt/steckbrief.md) | Steckbrief, Einreichungsformular, Roadmap, Scrum-Setup, Risk Register, Findings, Traceability |
| [Sprints](sprints/index.md) | Planning, Daily Journal, Review und Retrospektive pro Sprint |
| [Besprechungen](besprechungen/index.md) | Vorbereitung und Protokolle der Einzelbesprechungen mit den Experten |

Die Doku des Produkts selbst (Requirements, Design, Architekturentscheide, Guides) liegt im RDG-Repository, weil sie zum Tool gehört und dort weiterlebt.
