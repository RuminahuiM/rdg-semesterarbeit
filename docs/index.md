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

## Ziele und Stand

Alle vier Ziele sind Must. Details im [Einreichungsformular](projekt/einreichungsformular.md) und in den [Nachweisen](nachweise/testprotokoll.md).

<div class="grid cards" markdown>

-   **Z1 Sauberes DevOps-Projekt**

    ---

    Repository mit Branch-Schutz, CI-Pipeline und Kanban-Board

    **Erreicht** am 12.11.2026: ein fehlerhafter Pull Request wird blockiert, ein direkter Push auf `main` abgewiesen (T-01, T-02)

-   **Z2 Automatisches Deployment und Freigabe**

    ---

    Jeder Merge landet geprüft in der Testumgebung, ein Release gibt es nur nach meiner Freigabe

    **Erreicht** am 13.12.2026: 6 automatische Deployments, Release `v0.1.0` nach Freigabe (T-03 bis T-05, T-09, T-10)

-   **Z3 KI-Wartung als Versuch**

    ---

    Ein KI-Agent bearbeitet 8 Test-Issues, ich werte Ergebnis, Aufwand, Dauer und Kosten aus

    **Läuft:** erster Durchstich in 42 Minuten bis in die Testumgebung, die 8 Test-Issues folgen in Sprint 3

-   **Z4 Die KI bleibt eingeschränkt**

    ---

    Nur Pull Requests, keine Rechte auf Umgebungen, nur meine Issues

    **Läuft:** T-02, T-06 und T-08 bestanden, der Prompt-Injection-Test (T-07) folgt in Sprint 3

</div>

## Der Weg einer Änderung

So kommt eine Änderung von der Idee bis zum Release. Auf der Website lassen sich die Stationen einzeln durchklicken.

<div class="rg-steps" markdown>

1. **Issue:** Eine Aufgabe oder ein Fehler wird als Issue im RDG-Repository erfasst. Schreiben kann es jeder, bearbeiten kann der KI-Agent aber nur meine eigenen Issues.
2. **KI-Agent (optional):** Setze ich das Label `auto-maintain`, prüft zuerst ein Gate-Job, ob Issue und Label von mir sind. Dann liest der Agent das Issue und seine Regeln, ändert den Code auf einem eigenen Branch und führt die Prüfungen aus. Ohne Agent mache ich diesen Schritt selbst.
3. **Pull Request:** Jede Änderung kommt als Pull Request, also als Vorschlag zur Übernahme. Ein direkter Push auf `main` wird vom Ruleset abgewiesen, auch für mich (T-02).
4. **CI:** Sechs Prüfungen laufen automatisch: Code-Stil, API-Verträge, Tests der Engine, Web-App mit Browser-Tests, Infrastruktur und ein Sicherheits-Scan. Ist eine rot, lässt GitHub den Merge nicht zu (T-01).
5. **Merge:** Wenn alles grün ist und der Vorschlag passt, übernehme ich ihn auf `main`. Das ist der Schritt, der immer meine Entscheidung braucht, auch bei Code vom KI-Agenten.
6. **Testumgebung:** Nach dem Merge deployt die Pipeline von selbst: Anmeldung bei Azure ohne gespeichertes Passwort (OIDC), Plan mit Schutz vor Replace und Delete, Apply, Code, Web-App und am Schluss ein Smoke-Test (T-03, T-09).
7. **Freigabe:** Für ein Release setze ich einen Tag wie `v0.1.0`. Die ganze Kette läuft noch einmal und wartet dann auf meine Freigabe (T-04).
8. **Release:** Nach der Freigabe wird genau das getestete Paket veröffentlicht, mit Prüfsumme und Attestierung.

</div>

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
