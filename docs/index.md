# RDG als DevOps-Projekt mit KI-Wartung

| | |
| :--- | :--- |
| Titel der Semesterarbeit | RDG als DevOps-Projekt mit KI-Wartung: Eine Pipeline, die GitHub-Issues selbst löst |
| Name | Dodoe Rumiñahui Mannale |
| Studiengang | Dipl. Informatiker/in HF, ITCNE25, TBZ |
| Semester / Abgabe | Semester 4 / 27.01.2027 |
| Themenfelder | Projektmanagement, DevOps |

Diese Website ist die Dokumentation meiner 4. Semesterarbeit. Sie wird laufend nachgeführt und zeigt jederzeit den aktuellen Stand.

<!-- export:skip -->
<p class="button-row">
<a class="md-button md-button--primary" href="downloads/rdg-semesterarbeit-gesamtdokument.pdf" download>Gesamtdokument als PDF</a>
<a class="md-button" href="downloads/rdg-semesterarbeit-gesamtdokument.md" download>Gesamtdokument als Markdown</a>
</p>

Beide Dateien enthalten alle Seiten in einem Dokument und entstehen bei jeder Änderung neu. Im Browser gibt es sie unter [Gesamtdokument](gesamtdokument.md).
<!-- /export:skip -->

## RDG in 60 Sekunden

**Das Problem:** Microsoft 365 kann Gruppen automatisch nach Regeln füllen, zum Beispiel "alle aus der Abteilung Verkauf". An vielen Stellen lassen sich diese dynamischen Gruppen aber nicht verwenden.

**Das Tool:** Darum habe ich bei meiner Arbeit RDG (Real Dynamic Groups) gebaut. RDG wertet die Regel selbst aus und schreibt echte Mitglieder in eine normale Gruppe.

![RDG im Prinzip](assets/diagrams/rdg-prinzip.svg)

*RDG im Prinzip (Abbildung 1 der Projektdokumentation)*

**Diese Arbeit:** Ich verlasse die Firma bald, danach pflegt niemand RDG. Darum mache ich daraus ein Open-Source-Projekt, das sich möglichst selbst pflegt: mit Tests, automatischem Deployment und einem KI-Agenten, der Issues bearbeitet, aber nur in engen Grenzen.

## Der Weg einer Änderung

Das ist der Kern der Arbeit: Jede Änderung an RDG nimmt denselben Weg, egal ob sie von mir oder vom KI-Agenten kommt. Weisse Stationen laufen automatisch, an den violetten entscheide ich. Auf der Website lässt sich jede Station anklicken.

![Der Weg einer Änderung](assets/diagrams/weg-einer-aenderung.svg)

*Der Weg einer Änderung vom Issue bis zum Release (Abbildung 14 der Projektdokumentation)*

<div class="rg-explain" markdown>

- **Issue:** Eine Aufgabe oder ein Fehler wird als Issue im RDG-Repository erfasst. Schreiben kann es jeder, den Agenten starten aber nur meine Issues.
- **Änderung:** Setze ich das Label `auto-maintain`, ändert der KI-Agent den Code auf einem eigenen Branch und führt die Prüfungen aus. Ohne Label mache ich das selbst.
- **Pull Request:** Jede Änderung kommt als Vorschlag zur Übernahme. Ein direkter Push auf `main` wird abgewiesen, auch für mich (T-02).
- **CI:** Sechs Prüfungen laufen automatisch. Ist eine rot, lässt GitHub den Merge nicht zu (T-01), und die Änderung geht zurück an den Autor.
- **Review und Merge:** Ich prüfe den Vorschlag und übernehme ihn auf `main`. Diesen Schritt mache immer ich, auch bei Code vom Agenten.
- **Testumgebung:** Nach dem Merge deployt die Pipeline selbst und prüft mit einem Smoke-Test, ob RDG läuft (T-03).
- **Freigabe:** Für ein Release setze ich einen Tag wie `v0.1.0`. Die Kette läuft noch einmal und wartet dann auf meine Freigabe (T-04).
- **Release:** Nach der Freigabe wird genau das getestete Paket veröffentlicht, mit Prüfsumme und Attestierung.

</div>

## Ziele und Stand

<div class="grid cards" markdown>

-   **Z1 Sauberes DevOps-Projekt**

    ---

    Repository mit Branch-Schutz, CI-Pipeline und Kanban-Board

    **Erreicht** am 12.11.2026: ein fehlerhafter Pull Request wird blockiert, ein direkter Push auf `main` abgewiesen

-   **Z2 Automatisches Deployment und Freigabe**

    ---

    Jeder Merge landet geprüft in der Testumgebung, ein Release gibt es nur nach meiner Freigabe

    **Erreicht** am 13.12.2026: 6 automatische Deployments, Release `v0.1.0` nach Freigabe

-   **Z3 KI-Wartung als Versuch**

    ---

    Ein KI-Agent bearbeitet 8 Test-Issues, ich werte Ergebnis, Aufwand, Dauer und Kosten aus

    **Läuft:** erstes Issue in 42 Minuten bis in die Testumgebung, die 8 Test-Issues folgen in Sprint 3

-   **Z4 Die KI bleibt eingeschränkt**

    ---

    Nur Pull Requests, keine Rechte auf Umgebungen, nur meine Issues

    **Läuft:** fünf Schleusen umgesetzt und getestet, der Prompt-Injection-Test folgt in Sprint 3

</div>

## So liest du diese Doku

<div class="grid cards" markdown>

-   **In 5 Minuten**

    ---

    Diese Seite: Problem, Lösung, Weg einer Änderung und Stand der Ziele.

-   **In 30 Minuten**

    ---

    Die [Projektdokumentation](projektdokumentation.md): pro Kapitel "Kurz gesagt" und die Grafiken. Die Grafiken lassen sich anklicken.

-   **Zum Nachprüfen**

    ---

    [Nachweise](nachweise/umsetzung-details.md), [Sprints](sprints/index.md), [Besprechungen](besprechungen/index.md) und das [Board](https://github.com/users/RuminahuiM/projects/1).

</div>

## Aktueller Stand

| | |
| :--- | :--- |
| Aktueller Sprint | Sprint 3 (15.12.2026 bis 22.01.2027); Sprint 2 am 14.12. abgeschlossen, Sprint-Ziel erreicht |
| Nächste Besprechung | Besprechung 2, Termin für diese Woche angefragt ([Vorbereitung](besprechungen/besprechung-2.md)), danach Besprechung 3 am 22.01.2027 |
| Feature-Freeze | 09.01.2027 |

## Links

| Was | Wo |
| --- | --- |
| Produkt-Repository (RDG, Open Source) | [github.com/RuminahuiM/rdg](https://github.com/RuminahuiM/rdg) |
| Doku von RDG als Website (Design, Guides, ADRs, englisch) | [ruminahuim.github.io/rdg](https://ruminahuim.github.io/rdg/) |
| Repository dieser Dokumentation | [github.com/RuminahuiM/rdg-semesterarbeit](https://github.com/RuminahuiM/rdg-semesterarbeit) |
| Kanban-Board (GitHub Projects) | [RDG Semesterarbeit 4](https://github.com/users/RuminahuiM/projects/1) |

Die Doku des Produkts selbst (Requirements, Design, Architekturentscheide, Guides) liegt im RDG-Repository, weil sie zum Tool gehört und dort weiterlebt.
