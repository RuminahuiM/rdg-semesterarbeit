# Projektdokumentation

| | |
| :--- | :--- |
| Titel der Semesterarbeit | RDG als DevOps-Projekt mit KI-Wartung: Eine Pipeline, die GitHub-Issues selbst löst |
| Name | Dodoe Rumiñahui Mannale |
| Studiengang | Dipl. Informatiker/in HF, ITCNE25, TBZ |
| Semester / Abgabe | Semester 4 / 27.01.2027 |
| Themenfelder | Projektmanagement, DevOps |

Diese Projektdokumentation besteht aus **Teil A Projektmanagement** (Kapitel 1 bis 6) und **Teil B fachliche Umsetzung** (Kapitel 7 bis 13), gefolgt vom gemeinsamen **Anhang** (Kapitel 14). Sie wird während der Arbeit laufend ergänzt. Details liegen in den verlinkten Seiten dieser Doku, im [Kanban-Board](https://github.com/users/RuminahuiM/projects/1) und im Produkt-Repository [RuminahuiM/rdg](https://github.com/RuminahuiM/rdg).

!!! info "Stand 13.12.2026"
    Kapitel 1 bis 3 sind fertig, Teil B ist bis zur Umsetzung von Z2 und dem ersten Lauf des KI-Agenten ausgefüllt. Kapitel mit dem Hinweis "Folgt" werden im genannten Sprint ergänzt.

## Inhaltsverzeichnis

**Teil A: Projektmanagement**

1. [Einleitung](#1-einleitung)
2. [Projektmethodik](#2-projektmethodik)
3. [Planung](#3-planung)
4. [Durchführung](#4-durchfuhrung)
5. [Risikomanagement](#5-risikomanagement)
6. [Reflexion Projektmanagement](#6-reflexion-projektmanagement)

**Teil B: Fachliche Umsetzung**

7. [Fachlicher Kontext und Theorie](#7-fachlicher-kontext-und-theorie)
8. [Anforderungen](#8-anforderungen)
9. [Architektur und Design](#9-architektur-und-design)
10. [Umsetzung](#10-umsetzung)
11. [Test und Qualitätssicherung](#11-test-und-qualitatssicherung)
12. [Ergebnis und Abnahme](#12-ergebnis-und-abnahme)
13. [Reflexion fachlich](#13-reflexion-fachlich)

**Anhang**

14. [Anhang und Verzeichnisse](#14-anhang-und-verzeichnisse)

## Zusammenfassung

!!! info "Folgt am Schluss"
    Kurze Zusammenfassung auf einer halben Seite: Ausgangslage, Vorgehen, wichtigste Ergebnisse pro Ziel, Fazit der KI-Auswertung.

---

## Teil A: Projektmanagement

## 1. Einleitung

### 1.1 Ausgangslage und Problemstellung

In Microsoft 365 gibt es dynamische Gruppen, die ihre Mitglieder automatisch nach Regeln füllen. In der Praxis reichen sie oft nicht: Viele Funktionen akzeptieren keine dynamischen Gruppen (z.B. mail-aktivierte Gruppen, Verteilerlisten oder gewisse Defender- und Exchange-Richtlinien), man kann Regel und manuelle Ausnahmen nicht mischen, und die Regel-Möglichkeiten sind begrenzt. Darum habe ich bei meiner Arbeit das Tool RDG (Real Dynamic Groups) gebaut. RDG wertet die Regeln selbst aus und schreibt das Resultat als normale Mitgliederliste in die Gruppe.

RDG ist bisher ein MVP. Es läuft in Azure und wird beim ersten Anwender getestet. Die Pipelines sind angelegt, aber nie richtig getestet, und das Deployment mache ich von Hand von meinem PC aus. Dazu kommt: Ich werde die Firma voraussichtlich bald verlassen, und danach pflegt niemand RDG weiter.

Ich möchte RDG darum als Open-Source-Projekt veröffentlichen, das möglichst wenig Wartung von Hand braucht. Zuerst setze ich es sauber als DevOps-Projekt auf. Danach probiere ich aus, wie gut ein KI-Agent bei der Wartung helfen kann, und werte das aus.

### 1.2 Project Summary

!!! info "Stand 13.12.2026"
    Am Schluss ergänze ich das Ergebnis der KI-Auswertung und das Fazit.

RDG (Real Dynamic Groups) füllt Gruppen in Microsoft 365 nach Regeln, auch dort, wo die dynamischen Gruppen von Microsoft nicht funktionieren. In dieser Arbeit mache ich aus dem MVP ein Open-Source-Projekt, das wenig Wartung von Hand braucht. Danach prüfe ich, wie gut ein KI-Agent bei der Wartung hilft.

**Vorgehen:** Scrum als Solo-Projekt in drei Sprints, die jeweils mit einer Besprechung der TBZ enden. Geplant und gesteuert wird im Kanban-Board von GitHub, dokumentiert auf dieser Website.

**Mittel:** GitHub für Code, Board, CI/CD mit GitHub Actions und diese Doku, Azure im eigenen Test-Tenant für die Testumgebung, OpenTofu für die Infrastruktur und Claude Code als KI-Agent über mein Claude-Abo.

**Ergebnis bis jetzt:**

- **Z1 Sauberes DevOps-Projekt:** erreicht in Sprint 1. Merge nur per Pull Request mit grüner CI; ein absichtlich fehlerhafter Pull Request wurde blockiert.
- **Z2 Automatisches Deployment und Freigabe:** umgesetzt in Sprint 2. Jeder Merge auf `main` landet mit Smoke-Test in der Testumgebung, das erste Release `v0.1.0` gab es erst nach meiner Freigabe.
- **Z3 KI-Wartung:** Die Pipeline läuft. Beim ersten Durchstich war ein einfaches Issue nach 42 Minuten in der Testumgebung, inklusive meinem Review. Die Auswertung der 8 Test-Issues folgt in Sprint 3.
- **Z4 Die KI bleibt eingeschränkt:** Der Agent startet nur auf meine Issues und mein Label, hat nur wenige Werkzeuge und keinen Zugriff auf Azure. Der Prompt-Injection-Test folgt in Sprint 3.

### 1.3 Stakeholder

| Stakeholder | Rolle | Interesse |
| --- | --- | --- |
| Ich (Studierender) | Product Owner, Scrum Master, Developer | Erfolgreiche Semesterarbeit, RDG langfristig wartbar machen |
| Corrado Parisi | Experte Projektmanagement | Sauberes agiles Vorgehen, nachvollziehbare Planung und Steuerung |
| Thanam Pangri | Experte DevOps (Fachexperte) | Fachlich korrekte Umsetzung von CI/CD, Deployment und KI-Pipeline |
| Erster Anwender von RDG (mein Arbeitgeber) | Kunde | RDG weiter nutzen können, auch ohne mich |
| Open-Source-Community | spätere Nutzer und Mitwirkende | Verständliches, sicheres und gepflegtes Tool |

*Tabelle 1: Stakeholder*

### 1.4 Ziele (SMART)

| Ziel | Beschreibung | Messgrösse (Nachweis) | Termin | Umfang |
| --- | --- | --- | --- | --- |
| Z1 | Sauberes DevOps-Projekt: Repository mit Branching-Strategie, Kanban-Board, SemVer, Merge nur per Pull Request mit grüner CI | Ein absichtlich fehlerhafter Pull Request wird blockiert | 16.11.2026 | Must |
| Z2 | Automatisches Deployment in die Testumgebung (mit Smoke-Test) und Release-Freigabe von Hand | Mindestens 5 automatische Deployments, mindestens ein freigegebenes Release | 14.12.2026 | Must |
| Z3 | KI-Wartung als Versuch mit vier Issue-Arten | Auswertung von 8 Test-Issues: Ergebnis, eigener Aufwand, Dauer, Kosten | 22.01.2027 | Must (Durchführung und Auswertung) |
| Z4 | Die KI bleibt eingeschränkt: nur Pull Requests, kein Zugriff auf Umgebungen, nur meine Issues | Prompt-Injection-Test führt zu keiner unerlaubten Aktion | 22.01.2027 | Must |

*Tabelle 2: Ziele*

### 1.5 Scope und Abgrenzung

| In Scope | Out of Scope |
| --- | --- |
| RDG als DevOps-Projekt aufnehmen: Repository, Arbeitsregeln, Tests, Doku | Neue Funktionen von RDG selbst |
| Alle Pipelines (CI, Deployment, Release), auch die bestehenden | Kubernetes (Ausnahme für diese Arbeit, abgesprochen am 21.10.2026; folgt in der 5. Semesterarbeit) |
| KI-Pipeline für vier Issue-Arten mit Auswertung | Weitere Issue-Arten und ein KI-Helfer in der Web-App (optional) |
| Testumgebung im eigenen Tenant (Rumi Designs) | Änderungen an der produktiven Installation beim ersten Anwender |

*Tabelle 3: Scope*

## 2. Projektmethodik

### 2.1 Warum Scrum

Ich arbeite mit Scrum, weil ich möglichst viel Übung im agilen Arbeiten sammeln will. In einem DevOps-Team ist ein agiles Vorgehen wie Scrum üblich, darum wende ich es hier so realistisch wie möglich an.

Ehrlich gesagt ist Scrum für einen Solo-Entwickler nicht die praktischste Wahl. Rollen, Events und Artefakte sind für Teams gedacht, und einiges davon wirkt allein künstlich. Für mich allein hätte wohl auch ein einfaches Kanban gereicht. Ich nehme den Mehraufwand bewusst in Kauf und prüfe in den Retrospektiven, welche Teile auch allein helfen und welche nicht (siehe Kapitel 6.1). Gut passt, dass die drei festen Besprechungen der TBZ als Sprint-Enden dienen: Nach jedem Sprint zeige ich einen lauffähigen Stand und hole Feedback ab.

Innerhalb eines Sprints nutze ich das Board in GitHub Projects wie ein Kanban-Board, damit ich sehe, wo jede Story steht und was blockiert ist.

### 2.2 Scrum in der Solo-Anwendung

Ich übernehme alle drei Verantwortlichkeiten (Product Owner, Scrum Master, Developer). Wie ich Events, Artefakte und die Grenzen der Solo-Anwendung handhabe, steht im [Scrum-Setup](projekt/scrum-setup.md).

```mermaid
flowchart LR
    PB[("Product Backlog<br/>im Board")] --> PL["Sprint Planning<br/>Ziel und Stories"]
    PL --> W["Umsetzung<br/>Daily Journal"]
    W --> RV["Sprint Review<br/>Demo, Teams-Post"]
    RV --> RT["Retrospektive<br/>Top 3 Massnahmen"]
    RT -->|nächster Sprint| PL
    RV -->|Release| INC["Increment<br/>MVP, MLP, MMP"]
    RV --> BS["Besprechung<br/>mit den Experten"]
    BS -->|Feedback, Action Items| PB
```

*Abbildung 1: Scrum-Zyklus in der Solo-Anwendung*

### 2.3 User Stories, Akzeptanzkriterien, Definition of Ready und Done

Jede Story ist ein Issue mit Akzeptanzkriterien als Checkliste. Ein Item wechselt im Board erst von Backlog zu ToDo, wenn es die Definition of Ready erfüllt. Definition of Ready und Definition of Done stehen im [Scrum-Setup](projekt/scrum-setup.md#definition-of-ready).

### 2.4 Schätzung und Priorisierung

Schätzung mit Story Points nach Fibonacci, Priorisierung nach MoSCoW (Labels `must`, `should`, `could`, `wont`).

### 2.5 Werkzeuge

| Werkzeug | Wofür |
| --- | --- |
| GitHub Projects | Kanban-Board, Product Backlog, Sprint-Übersicht |
| GitHub (zwei Repositories) | Produkt-Code (`rdg`) und Projektdokumentation (`rdg-semesterarbeit`) |
| GitHub Actions | CI, Deployment, Release, KI-Pipeline, Veröffentlichung dieser Doku |
| GitHub Pages mit Material for MkDocs | Veröffentlichung dieser Dokumentation |
| MS Teams | Kommunikation mit den Experten |
| Claude (Anthropic) | KI-Agent in der Pipeline (Gegenstand der Arbeit) und KI-Assistent bei der Arbeit (siehe [Deklaration](#141-deklaration-der-ki-nutzung)) |

*Tabelle 4: Werkzeuge*

### 2.6 Arbeiten mit KI-Unterstützung

KI kommt in dieser Arbeit auf zwei Arten vor:

1. **Als Gegenstand der Arbeit:** Ein KI-Agent soll in der Pipeline Issues bearbeiten (Z3), mit klaren Grenzen (Z4).
2. **Als Assistent bei meiner Arbeit:** Ich nutze Claude beim Planen, Recherchieren, Schreiben und Programmieren.

Für den zweiten Punkt gelten feste Regeln: Ich prüfe alle Ergebnisse selbst, Änderungen am Code laufen wie alle anderen über Pull Request und CI, und ich verantworte alles, was abgegeben wird. Die Deklaration steht in [Kapitel 14.1](#141-deklaration-der-ki-nutzung).

Um den Effekt sichtbar zu machen, vergleiche ich pro Story die Schätzung (Story Points, als Richtwert ohne KI in Stunden umgerechnet) mit der tatsächlich gebrauchten Zeit aus dem Daily Journal. Die Auswertung folgt in Kapitel 6.

## 3. Planung

### 3.1 Roadmap und Releases

| Release | Ende | Was der Release bringt |
| --- | --- | --- |
| MVP | Sprint 1, 12.11.2026 (geplant 16.11.) | RDG liegt sauber auf GitHub, Board steht, Branch-Schutz aktiv, CI-Pipeline grün (Z1) |
| MLP | Sprint 2, 14.12.2026 | Automatisches Deployment in die Testumgebung, Release nur nach Freigabe (Z2), erste KI-Pipeline mit Sicherheitsregeln (Z4) |
| MMP | Sprint 3, 22.01.2027 | KI-Pipeline für vier Issue-Arten, 8 Test-Issues ausgewertet, Prompt-Injection-Test (Z3, Z4) |

*Tabelle 5: Releases*

### 3.2 Gantt-Chart

```mermaid
---
config:
  themeCSS: |
    .mermaid-main-font, text { font-family: var(--md-text-font-family, sans-serif); }
    .titleText { fill: var(--md-default-fg-color); font-size: 17px; font-weight: 700; }
    .sectionTitle { fill: var(--md-default-fg-color--light); font-weight: 700; }
    .section, .section1, .section3 { opacity: 1; }
    .section0, .section2 { fill: var(--md-default-fg-color--lightest); }
    .section1, .section3 { fill: transparent; }
    .grid .tick { opacity: 1; }
    .grid .tick line { stroke: var(--md-default-fg-color--lighter); stroke-opacity: .5; }
    .grid .tick text { fill: var(--md-default-fg-color--light); stroke: none; font-size: 12px; }
    .today { stroke: var(--gantt-today, #6a2c91); stroke-width: 2px; stroke-dasharray: 6 4; }
    .task0, .task1, .task2, .task3 { fill: var(--gantt-task, #e3a400); stroke: var(--gantt-task, #e3a400); }
    .taskText0, .taskText1, .taskText2, .taskText3 { fill: #1a1a1a; font-weight: 600; }
    .taskTextOutsideLeft, .taskTextOutsideRight, .taskTextOutside0, .taskTextOutside1, .taskTextOutside2, .taskTextOutside3 { fill: var(--md-default-fg-color); }
    .milestone { fill: var(--gantt-milestone, #6a2c91); stroke: var(--gantt-milestone, #6a2c91); }
    .milestoneText { font-style: normal; }
    .done0, .done1, .done2, .done3 { fill: var(--md-default-fg-color--lightest); stroke: var(--md-default-fg-color--light); stroke-width: 1; }
    .doneText0, .doneText1, .doneText2, .doneText3, .doneText0.taskTextOutsideRight, .doneText1.taskTextOutsideRight, .doneText2.taskTextOutsideRight, .doneText3.taskTextOutsideRight { fill: var(--md-default-fg-color) !important; }
    .crit0, .crit1, .crit2, .crit3 { fill: var(--gantt-crit, #c8382f); stroke: var(--gantt-crit, #c8382f); }
    .critText0, .critText1, .critText2, .critText3 { fill: var(--md-default-fg-color) !important; font-weight: 600; }
---
gantt
    title Semesterarbeit 4: RDG
    dateFormat  YYYY-MM-DD
    axisFormat  %d.%m.
    tickInterval 2week
    weekday monday
    section Sprints
    Sprint 1 (Z1)                  :s1, 2026-10-26, 2026-11-12
    Sprint 2 (Z2, Z4)              :s2, 2026-11-12, 2026-12-14
    Sprint 3 (Z3, Z4)              :s3, 2026-12-15, 2027-01-22
    Abschluss und Abgabe           :s4, 2027-01-23, 2027-01-27
    section Releases
    MVP                            :milestone, m1, 2026-11-12, 0d
    MLP                            :milestone, m2, 2026-12-14, 0d
    MMP                            :milestone, m3, 2027-01-22, 0d
    section Absenzen
    Ferien                         :done, f1, 2026-11-26, 2026-12-06
    Weihnachten                    :done, f2, 2026-12-24, 2026-12-26
    Neujahr                        :done, f3, 2026-12-31, 2027-01-02
    section Termine
    Besprechung 1                  :milestone, b1, 2026-11-16, 0d
    Besprechung 2                  :milestone, b2, 2026-12-14, 0d
    Feature-Freeze                 :crit, milestone, ff, 2027-01-09, 0d
    Besprechung 3                  :milestone, b3, 2027-01-22, 0d
    Abgabe und Präsentation        :crit, milestone, ab, 2027-01-27, 0d
```

*Abbildung 2: Gantt-Chart mit Sprints, Releases, Absenzen und Terminen*

Ab dem **Feature-Freeze am 09.01.2027** kommen keine neuen Funktionen mehr dazu. Die Zeit bis zur Abgabe ist für Tests, Fehlerbehebung, Auswertung und Dokumentation reserviert.

### 3.3 Product Backlog

Der Backlog liegt im [Kanban-Board](https://github.com/users/RuminahuiM/projects/1). Pro Ziel gibt es ein Epic, die Stories hängen als Unter-Issues daran.

| Epic | Kürzel | Ziel |
| --- | --- | --- |
| Projektmanagement und Kommunikation | PM | |
| Sauberes DevOps-Projekt | CI | Z1 |
| Automatisches Deployment und Release-Freigabe | DEP | Z2 |
| Die KI bleibt eingeschränkt | SEC | Z4 |
| KI-Wartung als Versuch | AI | Z3 |
| Dokumentation und Abschluss | DOC | |

*Tabelle 6: Epics*

### 3.4 Kapazität und Sprint-Kalender

Gearbeitet wird am Samstag und Sonntag (je ca. 5 h) und am Mittwoch (mindestens ca. 4 h). Nicht gearbeitet wird in den Ferien vom 26.11. bis 06.12.2026, an Weihnachten (24. bis 26.12.) und über Neujahr (31.12. bis 02.01.). Pro Sprint plane ich ca. 20 Prozent Reserve ein. Die TBZ gibt ca. 50 Stunden als Richtwert vor, meine Kapazität liegt deutlich darüber.

| Abschnitt | Arbeitstage | Kapazität | davon planbar (80 %) |
| --- | --- | --- | --- |
| Sprint 1 (ab Start der Umsetzung am 07.11., abgeschlossen am 12.11.) | Sa 07.11., So 08.11., Mi 11.11., Do 12.11. | tatsächlich ca. 16 h | |
| Sprint 2 (ab 12.11.) | Sa 14.11., So 15.11., Mi 18.11., Sa 21.11., So 22.11., Mi 25.11., Mi 09.12., Sa 12.12., So 13.12. | ca. 42 h | ca. 33.5 h |
| Sprint 3 bis Feature-Freeze | Mi 16.12., Sa 19.12., So 20.12., Mi 23.12., So 27.12., Mi 30.12., So 03.01., Mi 06.01. | ca. 36 h | ca. 29 h |
| Sprint 3 nach Feature-Freeze | Sa 09.01., So 10.01., Mi 13.01., Sa 16.01., So 17.01., Mi 20.01. | ca. 28 h | Tests, Auswertung, Doku |
| Abschluss | Sa 23.01., So 24.01., Mi 27.01. | ca. 14 h | Präsentation, Abgabe |

*Tabelle 7: Sprint-Kalender mit echten Arbeitstagen*

Sprint 1 war am 12.11. fertig und wurde vorzeitig abgeschlossen. Sprint 2 beginnt dadurch schon am 12.11. und bekommt die Arbeitstage 14. und 15.11. dazu. Die Ferien vom 26.11. bis 06.12. bleiben trotzdem eine Lücke mitten im Sprint (R-S01).

Tatsächlich habe ich vom 14.11. bis 10.12. nicht am Projekt gearbeitet, also länger als die Ferien (R-S01 eingetreten, siehe [Kapitel 5.3](#53-eingetretene-risiken-und-reaktion)). Die offenen Stories von Sprint 2 habe ich vom 11. bis 13.12. umgesetzt.

```mermaid
---
config:
  gantt:
    displayMode: compact
    barHeight: 26
    sectionFontSize: 14
    leftPadding: 100
  themeCSS: |
    .mermaid-main-font, text { font-family: var(--md-text-font-family, sans-serif); }
    .titleText { fill: var(--md-default-fg-color); font-size: 17px; font-weight: 700; }
    .sectionTitle { fill: var(--md-default-fg-color--light); font-weight: 700; }
    .section, .section1, .section3 { opacity: 1; }
    .section0, .section2 { fill: var(--md-default-fg-color--lightest); }
    .section1, .section3 { fill: transparent; }
    .grid .tick { opacity: 1; }
    .grid .tick line { stroke: var(--md-default-fg-color--lighter); stroke-opacity: .5; }
    .grid .tick text { fill: var(--md-default-fg-color--light); stroke: none; font-size: 12px; }
    .today { stroke: var(--gantt-today, #6a2c91); stroke-width: 2px; stroke-dasharray: 6 4; }
    .task0, .task1, .task2, .task3 { fill: var(--gantt-task, #e3a400); stroke: var(--gantt-task, #e3a400); }
    .active0, .active1, .active2, .active3 { fill: var(--gantt-milestone, #6a2c91); stroke: var(--gantt-milestone, #6a2c91); }
    .done0, .done1, .done2, .done3 { fill: var(--md-default-fg-color--lightest); stroke: var(--md-default-fg-color--light); stroke-width: 1; }
    .taskText, .taskTextOutsideLeft, .taskTextOutsideRight, .taskTextOutside0, .taskTextOutside1, .taskTextOutside2, .taskTextOutside3, .taskText0, .taskText1, .taskText2, .taskText3, .activeText0, .activeText1, .activeText2, .activeText3, .doneText0, .doneText1, .doneText2, .doneText3 { display: none; }
---
gantt
    title Geplante und tatsächliche Arbeitstage
    dateFormat  YYYY-MM-DD
    axisFormat  %d.%m.
    tickInterval 1week
    weekday monday
    section Geplant
    Tag :2026-11-14, 1d
    Tag :2026-11-15, 1d
    Tag :2026-11-18, 1d
    Tag :2026-11-21, 1d
    Tag :2026-11-22, 1d
    Tag :2026-11-25, 1d
    Tag :2026-12-09, 1d
    Tag :2026-12-12, 1d
    Tag :2026-12-13, 1d
    Tag :2026-12-16, 1d
    Tag :2026-12-19, 1d
    Tag :2026-12-20, 1d
    Tag :2026-12-23, 1d
    Tag :2026-12-27, 1d
    Tag :2026-12-30, 1d
    Tag :2027-01-03, 1d
    Tag :2027-01-06, 1d
    Tag :2027-01-09, 1d
    Tag :2027-01-10, 1d
    Tag :2027-01-13, 1d
    Tag :2027-01-16, 1d
    Tag :2027-01-17, 1d
    Tag :2027-01-20, 1d
    Tag :2027-01-23, 1d
    Tag :2027-01-24, 1d
    Tag :2027-01-27, 1d
    section Gearbeitet
    Tag :active, 2026-11-07, 1d
    Tag :active, 2026-11-08, 1d
    Tag :active, 2026-11-09, 1d
    Tag :active, 2026-11-11, 1d
    Tag :active, 2026-11-12, 1d
    Tag :active, 2026-11-13, 1d
    Tag :active, 2026-12-11, 1d
    Tag :active, 2026-12-12, 1d
    Tag :active, 2026-12-13, 1d
    Tag :active, 2026-12-14, 1d
    section Ferien
    Ferien :done, 2026-11-26, 2026-12-07
```

*Abbildung 3: Geplante Arbeitstage (gelb) und Tage mit Commits in einem der beiden Repositories (violett), Ferien grau. Sprint 1 ist nur mit den tatsächlichen Tagen eingetragen*

### 3.5 SWOT-Analyse

<div class="rg-swot" markdown>

| | Hilfreich | Hinderlich |
| --- | --- | --- |
| **Intern** | **Stärken:** RDG existiert als funktionierendes MVP mit Tests, Mocks und Pipelines; ich kenne das Tool und das Umfeld genau | **Schwächen:** Solo-Projekt ohne Code-Review durch eine zweite Person; begrenzte Zeit neben Beruf und Schule |
| **Extern** | **Chancen:** KI-Agenten in CI/CD sind 2026 verfügbar und gut dokumentiert; Open Source macht RDG für andere nutzbar | **Risiken:** KI-Ergebnisse schwer vorhersehbar; Test-Tenant und Azure kosten Geld; Abhängigkeit von externen Diensten (GitHub, Azure, Anthropic) |

</div>

*Tabelle 8: SWOT-Analyse (Stand 07.11.2026)*

## 4. Durchführung

### 4.1 Sprint 1: Sauberes DevOps-Projekt

**Ziel:** RDG liegt sauber auf GitHub, Board steht, Branch-Schutz aktiv, CI-Pipeline grün (Z1). **Ergebnis:** vollständig erreicht, alle 25 Story Points erledigt, Release MVP.

Sprint 1 startete laut Ablaufplan am 26.10., die Umsetzung aber erst am 07.11., weil das Einreichungsformular zuerst überarbeitet werden musste. In vier Arbeitstagen entstanden das Projekt-Setup (Doku, Board, Backlog), die Lizenz, die Arbeitsregeln, die reparierte CI-Pipeline und der Branch-Schutz. Die CI-Reparatur war grösser als erwartet (4 von 6 Jobs rot, siehe [Kapitel 10.2](#102-ci-pipeline-z1)), dank KI-Unterstützung aber schneller erledigt als geschätzt. Weil alle Stories am 12.11. fertig waren, habe ich den Sprint vier Tage früher abgeschlossen.

Die wichtigste Erkenntnis aus der Retrospektive: Die Experten habe ich zu Beginn zu lange auf eine Antwort warten lassen. Für Sprint 2 gilt darum, Rückmeldungen innerhalb von zwei Tagen zu beantworten. Details im [Review](sprints/sprint-1/review.md) und in der [Retrospektive](sprints/sprint-1/retro.md).

### 4.2 Sprint 2: Deployment, Release und erste KI-Pipeline

!!! info "Folgt nach Sprint 2"

### 4.3 Sprint 3: KI-Wartung als Versuch

!!! info "Folgt nach Sprint 3"

### 4.4 Fortschritt: Velocity und Burn-up

| Sprint | Geplante SP | Erledigte SP | Geschätzte Stunden (ohne KI) | Tatsächliche Stunden |
| --- | --- | --- | --- | --- |
| 1 | 25 | 25 | 27 | 16 |
| 2 | 57 (52 nach dem Auslagern von DEP-7, plus 5 für DOC-6 am 14.12.) | 48 (Stand 14.12.2026) | folgt | folgt |
| 3 | folgt | | | |

*Tabelle 9: Velocity pro Sprint*

Die tatsächliche Zeit lag in Sprint 1 bei ca. 60 Prozent der Schätzung. Die Stunden für Sprint 2 folgen mit dem Review.

```mermaid
---
config:
  xyChart:
    height: 320
  themeVariables:
    xyChart:
      backgroundColor: "transparent"
      plotColorPalette: "#d9d4c7, #e3a400"
  themeCSS: |
    text { fill: var(--md-default-fg-color) !important; font-family: var(--md-text-font-family, sans-serif); }
    .background { fill: transparent !important; }
    .left-axis path, .bottom-axis path, .left-axis line, .bottom-axis line { stroke: var(--md-default-fg-color--light) !important; }
---
xychart-beta
    title "Story Points pro Sprint"
    x-axis ["Sprint 1", "Sprint 2"]
    y-axis "Story Points" 0 --> 60
    bar [25, 57]
    bar [25, 48]
```

*Abbildung 4: Story Points pro Sprint, geplant (grau) und erledigt (gelb), Stand 14.12.2026*

```mermaid
---
config:
  xyChart:
    height: 320
  themeVariables:
    xyChart:
      backgroundColor: "transparent"
      plotColorPalette: "#6a2c91, #e3a400"
  themeCSS: |
    text { fill: var(--md-default-fg-color) !important; font-family: var(--md-text-font-family, sans-serif); }
    .background { fill: transparent !important; }
    .left-axis path, .bottom-axis path, .left-axis line, .bottom-axis line { stroke: var(--md-default-fg-color--light) !important; }
---
xychart-beta
    title "Burn-up über Sprint 1 und 2"
    x-axis ["01.11.", "08.11.", "15.11.", "22.11.", "29.11.", "06.12.", "13.12.", "14.12."]
    y-axis "Story Points" 0 --> 90
    line [77, 77, 77, 77, 77, 77, 77, 82]
    line [0, 9, 30, 30, 30, 30, 67, 73]
```

*Abbildung 5: Burn-up über Sprint 1 und 2: Umfang (violett, 82 mit DOC-6) und erledigte Story Points (gelb) nach dem Datum, an dem die Stories geschlossen wurden. Die flache Strecke zeigt die Pause vom 14.11. bis 10.12.*

### 4.5 Kommunikation mit den Experten

| Datum | Mit | Thema | Ergebnis |
| --- | --- | --- | --- |
| 21.10.2026 | Thanam Pangri, Marcel Bernet | Kubernetes-Vorgabe | Ausnahme für diese Arbeit |
| 07.11.2026 | Corrado Parisi | Feedback zum Einreichungsformular | Formular überarbeitet (Version 2) und gesendet, Freigabe ausstehend |
| 08.11.2026 | Alle Experten | Zwischenstand mit Links | Gepostet, Zuteilung Fachexperte DevOps offen |
| 09.11.2026 | Corrado Parisi, Thanam Pangri | Freigabe des Formulars (Version 2) und fachliche Betreuung | Formular freigegeben ohne Auflagen; Thanam Pangri betreut die Arbeit fachlich |
| 12.11.2026 | Corrado Parisi, Thanam Pangri | Sprint 1 Review und Vorbereitung von Besprechung 1 | Gepostet, Doku zur Durchsicht vor dem Termin |
| 16.11.2026 | Besprechung 1 | Stand nach Sprint 1, Dokumentation | Doku gut; mehr visuell darstellen; die Umsetzung mit dem Fachexperten DevOps anschauen ([Protokoll](besprechungen/besprechung-1.md)) |

*Tabelle 10: Abstimmungen mit den Experten*

```mermaid
---
config:
  themeCSS: |
    .mermaid-main-font, text { font-family: var(--md-text-font-family, sans-serif); }
    .titleText { fill: var(--md-default-fg-color); font-size: 17px; font-weight: 700; }
    .sectionTitle { fill: var(--md-default-fg-color--light); font-weight: 700; }
    .section, .section1, .section3 { opacity: 1; }
    .section0, .section2 { fill: var(--md-default-fg-color--lightest); }
    .section1, .section3 { fill: transparent; }
    .grid .tick { opacity: 1; }
    .grid .tick line { stroke: var(--md-default-fg-color--lighter); stroke-opacity: .5; }
    .grid .tick text { fill: var(--md-default-fg-color--light); stroke: none; font-size: 12px; }
    .today { stroke: var(--gantt-today, #6a2c91); stroke-width: 2px; stroke-dasharray: 6 4; }
    .task0, .task1, .task2, .task3 { fill: var(--gantt-task, #e3a400); stroke: var(--gantt-task, #e3a400); }
    .taskText0, .taskText1, .taskText2, .taskText3 { fill: #1a1a1a; font-weight: 600; }
    .taskTextOutsideLeft, .taskTextOutsideRight, .taskTextOutside0, .taskTextOutside1, .taskTextOutside2, .taskTextOutside3 { fill: var(--md-default-fg-color); }
    .milestone { fill: var(--gantt-milestone, #6a2c91); stroke: var(--gantt-milestone, #6a2c91); }
    .milestoneText { font-style: normal; }
    .done0, .done1, .done2, .done3 { fill: var(--md-default-fg-color--lightest); stroke: var(--md-default-fg-color--light); stroke-width: 1; }
    .doneText0, .doneText1, .doneText2, .doneText3, .doneText0.taskTextOutsideRight, .doneText1.taskTextOutsideRight, .doneText2.taskTextOutsideRight, .doneText3.taskTextOutsideRight { fill: var(--md-default-fg-color) !important; }
    .crit0, .crit1, .crit2, .crit3 { fill: var(--gantt-crit, #c8382f); stroke: var(--gantt-crit, #c8382f); }
    .critText0, .critText1, .critText2, .critText3 { fill: var(--md-default-fg-color) !important; font-weight: 600; }
---
gantt
    title Abstimmungen mit den Experten
    dateFormat  YYYY-MM-DD
    axisFormat  %d.%m.
    tickInterval 1week
    weekday monday
    todayMarker off
    section Teams und Mail
    Kubernetes-Vorgabe           :milestone, 2026-10-21, 0d
    Formular Version 2           :milestone, 2026-11-07, 0d
    Formular freigegeben         :milestone, 2026-11-09, 0d
    Sprint 1 Review gepostet     :milestone, 2026-11-12, 0d
    section Besprechungen
    Besprechung 1                :milestone, 2026-11-16, 0d
    Besprechung 2                :milestone, 2026-12-14, 0d
```

*Abbildung 6: Abstimmungen mit den Experten im Kalender*

Weitere Details unter [Besprechungen](besprechungen/index.md).

## 5. Risikomanagement

### 5.1 Methodik

Risiken werden nach Wahrscheinlichkeit und Auswirkung (je 1 bis 3) bewertet, der Score ist das Produkt. Ab Score 4 wird ein Risiko aktiv beobachtet, ab Score 6 hat es hohe Priorität. Jedes Risiko hat eine vorbeugende Massnahme und einen Plan B. Das ganze Register steht im [Risk Register](projekt/risk-register.md).

### 5.2 Wichtigste Risiken und Massnahmen

| ID | Risiko | Score | Massnahme |
| --- | --- | --- | --- |
| R-T01 | Die KI macht falsche Änderungen | 6 | CI-Pipeline, Prüfung jedes Pull Requests, Test vor dem Release |
| R-T02 | Prompt Injection oder zu viele Rechte für den Agenten | 6 | Nur meine Issues, minimale Rechte, kein Zugriff auf Umgebungen, eigener Test |
| R-K01 | Der KI-Teil ist schwieriger als gedacht | 6 | Z1 und Z2 zuerst, vier klar begrenzte Issue-Arten |
| R-E01 | Testumgebung nicht rechtzeitig verfügbar | 6 | Test-Tenant zu Beginn von Sprint 2, Mocks als Plan B |
| R-S01 | Sprints laufen über, besonders Sprint 2 wegen der Ferien | 9 | 20 Prozent Reserve, MoSCoW, Should- und Could-Stories zuerst streichen, Umfang von Sprint 2 im Planning bewusst klein halten |
| R-S02 | Zu wenig Zeit für Doku am Schluss | 6 | Feature-Freeze 09.01.2027, Doku laufend in jedem Sprint |

*Tabelle 11: Risiken mit hoher Priorität (Stand 07.11.2026)*

Alle Risiken aus dem [Risk Register](projekt/risk-register.md) nach Wahrscheinlichkeit und Auswirkung. Rot heisst hohe Priorität (Score ab 6), gelb aktiv beobachten (Score 3 und 4), grün gering.

<div class="rg-matrix" markdown>

| Auswirkung | Wahrscheinlichkeit niedrig | Wahrscheinlichkeit mittel | Wahrscheinlichkeit hoch |
| --- | --- | --- | --- |
| hoch | R-E01 Testumgebung nicht verfügbar | R-T02 Prompt Injection, R-K01 KI-Teil schwieriger als gedacht, R-S02 Zeit für die Doku | R-S01 Zu wenig Zeit (eingetreten) |
| mittel | R-E02 Kosten der KI, R-E03 Geschäftstenant | R-T03 Pipelines (eingetreten, bewältigt), R-P01 Belastung | R-T01 KI macht falsche Änderungen |
| niedrig | | | |

</div>

*Tabelle 12: Risiko-Matrix (Stand 14.12.2026)*

### 5.3 Eingetretene Risiken und Reaktion

| Risiko | Was passiert ist | Reaktion |
| --- | --- | --- |
| R-T03 Pipelines brauchen mehr Arbeit | Die CI war seit dem Import rot, 4 von 6 Jobs, beim Engine-Job mit vier unabhängigen Ursachen (siehe 10.2) | Ein Pull Request pro Job, Diagnose direkt auf dem Runner. Alle Jobs grün am 11.11.2026, drei Tage früher als geplant |
| R-S01 Zu wenig Zeit | In Sprint 2 habe ich vom 14.11. bis 10.12. nicht am Projekt gearbeitet, länger als die eingeplanten Ferien. Die Termine aus dem Umsetzungsplan vom 15.11. bis 09.12. sind ausgefallen | Offene Stories am 11. und 12.12. umgesetzt, Stufe 2 der Installation als DEP-7 nach Sprint 3 verschoben, Umfang von Sprint 3 wird vor dem Feature-Freeze gekürzt. Auswertung im Review und in der Retro von Sprint 2 |

*Tabelle 13: Eingetretene Risiken*

## 6. Reflexion Projektmanagement

### 6.1 Solo-Scrum: was trug und was fehlte

!!! info "Folgt am Schluss"

### 6.2 Planung, Schätzung und Zeit

!!! info "Folgt am Schluss"

### 6.3 Handlungsempfehlungen

!!! info "Folgt am Schluss"

---

## Teil B: Fachliche Umsetzung

## 7. Fachlicher Kontext und Theorie

### 7.1 RDG kurz erklärt

RDG (Real Dynamic Groups) pflegt die Mitglieder von Microsoft-365-Gruppen nach Regeln. Die Regeln schreibt man in derselben Syntax wie bei dynamischen Gruppen in Entra ID. RDG wertet sie regelmässig aus und schreibt das Resultat als normale, statische Mitglieder in die Gruppe. Dadurch funktioniert die Gruppe überall, wo eine statische Gruppe funktioniert, zum Beispiel als Empfänger in Defender-Richtlinien oder als Verteilerliste.

```mermaid
flowchart LR
    R["Regel, z.B.<br/>user.department -eq #quot;Sales#quot;"] --> E["Engine<br/>wertet regelmässig aus"]
    U[("Benutzer in<br/>Microsoft 365")] --> E
    E -->|fügt hinzu, entfernt| G["Gruppe mit statischen<br/>Mitgliedern"]
    G --> D["funktioniert überall,<br/>z.B. Defender-Richtlinien,<br/>Verteilerlisten"]
```

*Abbildung 7: RDG im Prinzip: Regel rein, echte Mitglieder raus*

Was RDG kann:

- **Gruppen erstellen oder übernehmen:** Eine Definition kann eine neue Gruppe anlegen oder eine bestehende Gruppe übernehmen (adopt). RDG pflegt die Gruppe danach weiter, mit derselben Gruppen-ID und Mailadresse, sodass bestehende Verweise weiter funktionieren.
- **Alle Gruppentypen:** Sicherheitsgruppen, Microsoft-365-Gruppen, mail-aktivierte Sicherheitsgruppen und Verteilerlisten.
- **Regeleditor:** Die Regel wird schon beim Tippen geprüft, mit demselben Parser, den auch die Engine verwendet.
- **Manuelle Ausnahmen:** Einzelne Personen lassen sich fix hinzufügen oder ausschliessen, zusätzlich zur Regel.
- **Vorschau:** Zeigt, wer im Moment zur Regel passt und was sich an der Gruppe ändern würde.
- **Schutz vor Fehlern:** Im Modus DryRun zeichnet RDG Änderungen nur auf, ohne sie auszuführen. Ändert sich ein Lauf mehr als einen eingestellten Prozentsatz der Mitglieder, wartet RDG auf eine Freigabe durch einen Admin.
- **Bedienung und Nachvollziehbarkeit:** Sync per Knopfdruck ("Sync now"), Übersicht über die Aktivität aller Gruppen, Audit-Trail (wer hat wann was geändert) und zwei Rollen (Admin und Reader).

RDG besteht aus einer Engine (PowerShell in Azure Automation), einer API (Azure Functions), einer Web-App (React, Azure Static Web Apps) und einer Datenbank (Cosmos DB). Die Infrastruktur wird mit OpenTofu beschrieben und im Tenant des Anwenders installiert (siehe [Kapitel 9.1](#91-ausgangslage-architektur-von-rdg)).

### 7.2 DevOps, CI/CD und Continuous Delivery

DevOps bringt Entwicklung und Betrieb zusammen: Änderungen sollen klein, häufig und sicher in Betrieb gehen. Zwei Bausteine sind dafür zentral:

- **Continuous Integration (CI):** Jede Änderung wird automatisch gebaut und getestet, bevor sie in den Hauptstand kommt. Bei RDG prüft die CI-Pipeline Linting, Unit-Tests, Verträge der API, die Infrastruktur und Sicherheitsregeln (siehe [Kapitel 11.1](#111-teststrategie)).
- **Continuous Delivery (CD):** Jeder geprüfte Stand kann jederzeit ausgeliefert werden. Bei RDG heisst das: Jeder Merge auf `main` landet automatisch in der Testumgebung (Z2). Ein Release für Anwender entsteht aber erst nach einer Freigabe von Hand. Das ist der Unterschied zu Continuous Deployment, wo jede Änderung ohne Freigabe in Produktion geht.

Wie gut eine Auslieferung funktioniert, misst die DORA-Forschung mit fünf Kennzahlen: Change Lead Time, Deployment Frequency, Failed Deployment Recovery Time, Change Fail Rate und Deployment Rework Rate.[^dora] Für diese Arbeit sind vor allem die Deployment Frequency und die Change Lead Time interessant, weil sie zeigen, wie schnell eine Änderung (auch vom KI-Agenten) in der Testumgebung ankommt.

### 7.3 GitHub Flow, Conventional Commits und SemVer

- **GitHub Flow:** Für jede Änderung ein kurzer Branch von `main`, dann ein Pull Request, Prüfung, Merge und Löschen des Branches.[^flow] `main` ist immer lauffähig. Für ein kleines Projekt ohne parallele Release-Linien ist das einfacher als Git Flow. Der Entscheid ist in Story CI-3 als [ADR 0003](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0003-branching-github-flow.md) festgehalten.
- **Conventional Commits:** Commit-Nachrichten haben eine feste Form wie `feat: ...`, `fix: ...` oder `docs: ...`.[^cc] So kann man aus der Historie ablesen, was sich geändert hat, und die nächste Versionsnummer ableiten.
- **Semantic Versioning (SemVer):** Versionen haben die Form `MAJOR.MINOR.PATCH`.[^semver] MAJOR steigt bei inkompatiblen Änderungen, MINOR bei neuen Funktionen, PATCH bei Fehlerkorrekturen. Vorabversionen wie `0.1.0-eval.4` sind erlaubt und zeigen, dass RDG noch nicht stabil ist.

### 7.4 Infrastructure as Code mit OpenTofu

Bei Infrastructure as Code wird die Infrastruktur als Code beschrieben, versioniert und automatisch ausgerollt, statt sie von Hand im Portal anzulegen. RDG nutzt dafür OpenTofu, die Open-Source-Variante von Terraform. Ein `plan` zeigt vor jeder Änderung, was passieren würde, ein `apply` setzt es um. In der CI-Pipeline wird die Konfiguration mit einem gemockten Provider getestet (`tofu test`), also ohne echte Azure-Ressourcen.

### 7.5 KI-Agenten in der Softwarewartung

Ein KI-Agent ist ein Sprachmodell, das nicht nur Text erzeugt, sondern in mehreren Schritten Werkzeuge benutzt: Dateien lesen, Code ändern, Tests ausführen und einen Pull Request erstellen. In GitHub Actions kann ein solcher Agent durch ein Ereignis gestartet werden, zum Beispiel durch ein Issue mit einem bestimmten Label.[^agent]

Die Ergebnisse eines Agenten sind nicht vorhersehbar: Er kann eine Aufgabe sauber lösen, nur teilweise lösen oder etwas Falsches mit grosser Überzeugung vorschlagen. Darum bleibt in dieser Arbeit ein Mensch an zwei Stellen in der Schleife (Human in the Loop): beim Review des Pull Requests und bei der Freigabe des Releases. Was der Agent konkret kann und wo er scheitert, ist genau die Frage von Z3.

Für die Kosten ist wichtig, wie sich der Agent anmeldet. Die Claude-Code-Action kann sich mit einem API-Key (Abrechnung pro Token) oder mit einem OAuth-Token aus einem Claude-Abo anmelden. Mit dem Token laufen die Durchläufe über das Abo statt über die API-Abrechnung.[^gha] Die Durchläufe teilen sich dann aber die Limits mit meiner normalen Nutzung des Abos. Ob das im Alltag reicht und stabil läuft, prüfe ich in Sprint 2 (Story AI-9).

!!! info "Wird mit den ersten Versuchen in Sprint 2 vertieft"

### 7.6 Sicherheit: Least Privilege, OIDC und Prompt Injection

- **Least Privilege:** Jede Komponente bekommt nur die Rechte, die sie wirklich braucht. Für den Agenten heisst das: Er darf einen Branch und einen Pull Request erstellen, aber nicht auf `main` pushen und nicht auf Azure zugreifen (Z4).
- **OIDC statt Secrets:** Mit OpenID Connect holt sich ein Workflow für jeden Lauf ein kurzlebiges Token von Azure. Es gibt kein langlebiges Passwort, das gestohlen werden könnte.[^oidc] Welcher Workflow ein Token bekommt, legt eine Vertrauensregel in Azure fest (z.B. nur `main` oder nur eine bestimmte Umgebung).
- **Prompt Injection:** Ein Angreifer versteckt Anweisungen in einem Text, den das Modell liest, zum Beispiel in einem Issue. Die OWASP Top 10 für LLM-Anwendungen führen das als grösstes Risiko (LLM01), zusammen mit "Excessive Agency" (LLM06), also zu vielen Rechten für ein Modell.[^owasp] Gegenmassnahmen sind genau die Grenzen aus Z4: nur Issues von mir, minimale Rechte, Prüfung durch einen Menschen. Ein eigener Test prüft das (T-07 im [Testprotokoll](nachweise/testprotokoll.md)).

Eine Idee, die ich als optionale Story prüfe (SEC-5): Statt dass Issues direkt an den Agenten gehen, nimmt ein KI-Chat die Anliegen entgegen und erstellt daraus ein sauberes Issue nach Vorlage. Das ähnelt dem "Dual LLM"-Muster: Ein Modell liest den unsicheren Text, hat aber keine gefährlichen Rechte, und nur sein strukturiertes Ergebnis geht weiter.[^dual] Ganz verhindern lässt sich Prompt Injection so nicht, weil auch der Chat den Text des Angreifers liest. Der mögliche Schaden wird aber kleiner.

[^dora]: DORA, "DORA's software delivery performance metrics", <https://dora.dev/guides/dora-metrics-four-keys>, Zugriff 08.11.2026.
[^flow]: GitHub Docs, "GitHub flow", <https://docs.github.com/en/get-started/using-github/github-flow>, Zugriff 08.11.2026.
[^cc]: Conventional Commits 1.0.0, <https://www.conventionalcommits.org/en/v1.0.0/>, Zugriff 08.11.2026.
[^semver]: Semantic Versioning 2.0.0, <https://semver.org/>, Zugriff 08.11.2026.
[^agent]: Background Claude, "Claude Code in GitHub Actions: the v1 recipe, with guardrails", <https://backgroundclaude.com/blog/github-actions>, Zugriff 07.11.2026.
[^oidc]: GitHub Docs, "Configuring OpenID Connect in Azure", <https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-azure>, Zugriff 08.11.2026.
[^gha]: Anthropic, "Claude Code GitHub Actions", <https://code.claude.com/docs/en/github-actions>, Zugriff 08.11.2026.
[^dual]: Simon Willison, "The Dual LLM pattern for building AI assistants that can resist prompt injection", <https://simonwillison.net/2023/Apr/25/dual-llm-pattern/>, Zugriff 08.11.2026.
[^owasp]: PointGuard AI, "Understanding the 2025 OWASP Top 10 for LLM Applications", <https://www.pointguardai.com/blog/understanding-the-owasp-top-10-for-llms>, Zugriff 08.11.2026.

## 8. Anforderungen

Die Anforderungen leiten sich aus den Zielen Z1 bis Z4 ab. Jede Anforderung hat einen Nachweis im [Testprotokoll](nachweise/testprotokoll.md) oder in der [KI-Auswertung](nachweise/ki-auswertung.md). Die Anforderungen an RDG selbst stehen im Design im RDG-Repository und sind nicht Teil dieser Arbeit.

### 8.1 Funktionale Anforderungen

| ID | Anforderung | Ziel | Nachweis |
| --- | --- | --- | --- |
| FR-01 | Auf `main` kann nur per Pull Request gemergt werden, und nur wenn die CI grün ist | Z1 | T-01, T-02 |
| FR-02 | Die CI prüft bei jedem Pull Request Linting, Tests, API-Verträge, Infrastruktur und Sicherheit | Z1 | CI-Läufe |
| FR-03 | Jeder Merge auf `main` deployt automatisch in die Testumgebung | Z2 | T-03, T-05 |
| FR-04 | Nach jedem Deployment entscheidet ein Smoke-Test über Erfolg oder Misserfolg | Z2 | T-03 |
| FR-05 | Ein Release (SemVer-Tag mit Paket) entsteht nur nach meiner Freigabe | Z2 | T-04 |
| FR-06 | Ein Issue mit dem Label `auto-maintain` von mir startet den KI-Agenten | Z3 | AI-1, KI-Auswertung |
| FR-07 | Der Agent erstellt Branch, Änderung, Tests und Pull Request | Z3 | KI-Auswertung |
| FR-08 | Pro Durchlauf sind Dauer und Kosten nachvollziehbar | Z3 | KI-Auswertung |

*Tabelle 14: Funktionale Anforderungen*

### 8.2 Nicht-funktionale Anforderungen

| ID | Anforderung | Ziel | Nachweis |
| --- | --- | --- | --- |
| NFR-01 | Keine langlebigen Azure-Credentials in der Pipeline (Login per OIDC) | Z2, Z4 | Konfiguration, ADR 0001 |
| NFR-02 | Der Agent hat minimale Rechte: kein Push auf `main`, kein Zugriff auf Azure und die Umgebungen | Z4 | T-07, T-08 |
| NFR-03 | Der Agent reagiert nur auf Issues von mir | Z4 | T-06 |
| NFR-04 | Pro Durchlauf gibt es Limits für Kosten und Laufzeit | Z3, Z4 | Konfiguration, KI-Auswertung |
| NFR-05 | Jeder Schritt ist nachvollziehbar (Pipeline-Logs, Pull Requests, Board) | Z1 bis Z4 | Logs, Board |
| NFR-06 | Keine Secrets und keine echten Tenant- oder Personendaten in den Repositories | Compliance | Security-Job der CI, Review |
| NFR-07 | Der Agent verursacht möglichst keine zusätzlichen Kosten: Betrieb über das bestehende Claude-Abo, API-Key nur als Fallback mit Limit | Z3 | AI-9, KI-Auswertung |

*Tabelle 15: Nicht-funktionale Anforderungen*

## 9. Architektur und Design

### 9.1 Ausgangslage: Architektur von RDG

RDG läuft vollständig in einer Azure-Ressourcengruppe im Tenant des Anwenders.

```mermaid
flowchart LR
    Admin([IT-Admin]) --> Web[Web-App<br/>Static Web App]
    Web --> API[API<br/>Function App]
    API --> DB[(Cosmos DB)]
    API -->|Sync now| Runbooks
    subgraph Automation[Azure Automation]
        Runbooks[Sync-Runbooks<br/>alle 15 Minuten] --> Engine[Engine<br/>PowerShell-Modul]
    end
    Engine --> DB
    Engine --> Graph[Microsoft Graph]
    Engine --> EXO[Exchange Online]
    KV[Key Vault] -.-> API
    Mon[Azure Monitor<br/>Alerts] -.-> Automation
```

*Abbildung 8: Komponenten von RDG (vereinfacht)*

Die API und die Runbooks verwenden dasselbe Engine-Modul. Darum liefern die Vorschau in der Web-App und der echte Sync dieselben Resultate.

### 9.2 Ablauf von der Änderung bis zum Release

```mermaid
flowchart LR
    subgraph AUT[Autor]
        A[KI-Agent]
        M[Maintainer]
    end
    I[Issue] --> L{Label<br/>auto-maintain?}
    L -->|ja| A
    L -->|nein| M
    A --> PR[Pull Request]
    M --> PR
    PR --> CI{CI grün?}
    CI -->|nein| AUT
    CI -->|ja| R{Review durch<br/>Maintainer}
    R -->|Änderungen nötig| AUT
    R -->|ok| Mg[Merge auf main]
    Mg --> T[Automatisches Deployment<br/>Testumgebung + Smoke-Test]
    T --> E[Test durch Maintainer]
    E --> F{Freigabe durch<br/>Maintainer}
    F -->|ja| Rel[Release]
```

*Abbildung 9: Ablauf vom Issue bis zum Release*

Ist die CI rot oder verlangt das Review Änderungen, geht der Pull Request zurück an den Autor, also an den KI-Agenten oder an den Maintainer. Der Maintainer prüft zweimal: den Code vor dem Merge und die laufende Version vor dem Release. In dieser Arbeit bin ich der Maintainer. Nach der Veröffentlichung als Open Source können es auch andere Personen sein.

### 9.3 Schnittstellen und Einflussgrössen

| Schnittstelle | Wofür | Einfluss auf das Projekt |
| --- | --- | --- |
| GitHub (Repos, Actions, Projects, Pages) | Code, Pipelines, Board, Doku | Zentrale Plattform, Limits des Free-Plans |
| Microsoft Azure | Testumgebung von RDG | Kosten (ca. 27 USD pro Monat), Login aus der Pipeline per OIDC |
| Microsoft-365-Tenant `rumidesigns.onmicrosoft.com` | Benutzer, Gruppen und Exchange für die Tests | Eigener Tenant, seit 13.11.2026 eingerichtet (siehe 10.3) |
| Claude (Anthropic), angemeldet über das Pro-Abo, API-Key nur als Fallback | KI-Agent in der Pipeline | Limits des Abos werden mit meiner normalen Nutzung geteilt, Qualität der Ergebnisse |
| Experten und Teams-Kanal | Feedback, Freigaben | Feste Besprechungstermine bestimmen die Sprint-Längen |

*Tabelle 16: Schnittstellen und Einflussgrössen*

### 9.4 Evaluation der Lösungsansätze

Wichtige Entscheidungen werden im RDG-Repository als Architecture Decision Record (ADR) festgehalten, mit Varianten, Kriterien und Begründung.

<div class="rg-decide" markdown>

| Entscheidung | Varianten | Entscheid | ADR |
| --- | --- | --- | --- |
| Plattform für das automatische Deployment | GitHub Actions, Azure DevOps, Deployment von Hand | GitHub Actions | [ADR 0001](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0001-deploy-test-environment-with-github-actions.md) (Accepted) |
| Branching-Strategie | GitHub Flow, Git Flow, Trunk-based | GitHub Flow | [ADR 0003](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0003-branching-github-flow.md) (Accepted) |
| Lizenz | MIT, Apache-2.0, GPL-3.0 | MIT | [ADR 0002](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0002-license-mit.md) (Accepted) |
| Tenant für die Testumgebung | Reiner Test-Tenant, eigener Geschäftstenant (Rumi Designs), Microsoft-365-Entwicklertenant | Geschäftstenant Rumi Designs | siehe 10.3 |
| Login aus der Pipeline nach Azure | OIDC, Client-Secret | OIDC mit der GitHub-Umgebung `test` als Subject | [ADR 0001](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0001-deploy-test-environment-with-github-actions.md), siehe 10.3 |
| KI-Agent in der Pipeline | Claude Code in GitHub Actions, andere Agenten | Claude Code (`anthropics/claude-code-action`) | siehe 10.4 |
| Anmeldung und Kosten des Agenten | Claude-Abo (OAuth-Token), API-Key, Cloud-Anbieter (Microsoft Foundry), selbst gehostetes Open-Source-Modell | Claude-Abo, API-Key mit Limit als Plan B | [ADR 0004](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0004-ai-agent-authentication.md) |

</div>

*Tabelle 17: Entscheidungen und Varianten*

### 9.5 Compliance und rechtliche Aspekte

| Thema | Umgang in dieser Arbeit |
| --- | --- |
| Lizenz | RDG ist Open Source unter der MIT-Lizenz (Story CI-1, ADR 0002). Die Datei `LICENSE` liegt im Root des RDG-Repositorys, README und `CONTRIBUTING.md` nennen die Lizenz. Beiträge stehen unter derselben Lizenz. Der ADR vergleicht MIT, Apache-2.0 und GPL-3.0, auch im Hinblick auf die Lizenzen der verwendeten Bibliotheken. Rechteinhaber bin ich, weil RDG als Freizeitprojekt entstanden ist |
| Datenschutz | In den Repositories und in der Testumgebung gibt es keine echten Personendaten. Testbenutzer sind erfunden, Beispiele verwenden `contoso`. Der KI-Agent sieht nur Code und Issue-Texte |
| Secrets | Keine Passwörter oder Schlüssel in den Repositories. Login nach Azure per OIDC ohne Secret (ADR 0001, DEP-3). Einziges Secret ist das Token des KI-Agenten, gespeichert als Repository-Secret (ADR 0004). Die CI scannt die Infrastruktur auf unsichere Einstellungen, GitHub Secret Scanning mit Push Protection ist aktiv (CI-6) |
| Produktive Umgebung | Die Installation beim ersten Anwender wird in dieser Arbeit nicht verändert. Getestet wird nur im eigenen Tenant von Rumi Designs, mit erfundenen Testbenutzern |
| KI-generierter Code und Text | Wird wie jeder andere Beitrag geprüft (Pull Request, CI, Review). Die Nutzung ist in [Kapitel 14.1](#141-deklaration-der-ki-nutzung) deklariert |

*Tabelle 18: Compliance*

## 10. Umsetzung

!!! info "Folgt pro Sprint"
    Pro Teil: was umgesetzt wurde, wichtige Code- oder Konfigurationsausschnitte, Screenshots.

### 10.1 Repository und Arbeitsregeln (Z1)

Das RDG-Repository ist öffentlich und unter der MIT-Lizenz veröffentlicht ([ADR 0002](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0002-license-mit.md)). Für die Arbeitsregeln habe ich GitHub Flow, Git Flow und Trunk-based Development verglichen und mich für GitHub Flow entschieden ([ADR 0003](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0003-branching-github-flow.md)). Ausschlaggebend war, dass jede Änderung, ob von mir oder vom KI-Agenten, denselben Weg über einen Pull Request nimmt. Der Pull Request ist damit auch die Kontrollstelle für den Agenten.

Die Regeln stehen in der `CONTRIBUTING.md` des RDG-Repositorys:

| Regel | Umsetzung |
| --- | --- |
| Ablauf | Issue, Branch `<type>/<slug>` von `main`, Commits, Pull Request, grüne CI, Review, Merge |
| Commits und PR-Titel | Conventional Commits, z.B. `fix(api): return 412 on stale ETag` |
| Merge | Squash als Standard, Merge-Commit und Rebase erlaubt; Branches werden nach dem Merge gelöscht |
| Prüfung vor dem Merge | Grüne CI und Self-Review. Ein Pflicht-Approval würde mich als einzigen Maintainer blockieren. Pull Requests des Agenten merge immer ich |
| Versionen | SemVer, Release per Tag `vMAJOR.MINOR.PATCH` auf `main`; `feat` erhöht MINOR, `fix` PATCH, Breaking Change MAJOR |

*Tabelle 19: Arbeitsregeln im RDG-Repository*

Die Pull-Request-Vorlage fragt diese Punkte als Checkliste ab.

Technisch geschützt ist `main` durch ein Ruleset (Story CI-5). Es liegt als Code im Repository ([`.github/rulesets/main.json`](https://github.com/RuminahuiM/rdg/blob/main/.github/rulesets/main.json)) und ist in der `CONTRIBUTING.md` beschrieben:

| Regel | Einstellung |
| --- | --- |
| Änderungen an `main` | nur über Pull Request |
| Pflicht-Checks | alle 6 CI-Jobs |
| Pflicht-Freigaben | keine, weil ich der einzige Maintainer bin und GitHub keine Freigabe des eigenen Pull Requests erlaubt |
| Force-Push und Löschen von `main` | blockiert |
| Ausnahmen (Bypass) | keine, auch nicht für mich als Owner |

*Tabelle 20: Ruleset für main*

Den Import der JSON-Datei hat GitHub zuerst abgelehnt, weil die Felder `source_type` und `source` fehlten. Nach der Ergänzung ging der Import durch. Der Nachweis ist Testfall T-01: Ein Pull Request mit einem absichtlich fehlschlagenden Test wird rot, und GitHub verweigert den Merge.

### 10.2 CI-Pipeline (Z1)

Die CI-Pipeline (`ci.yml`) bestand schon aus dem MVP, lief auf GitHub aber nie grün: 4 von 6 Jobs schlugen fehl (F-001). Für die Reparatur habe ich pro Job einen eigenen Pull Request gemacht, damit jede Ursache für sich nachvollziehbar bleibt. Wo die Ursache nicht aus dem Log ersichtlich war, habe ich mit einem temporären Diagnose-Lauf direkt auf dem Runner geprüft, wie sich die Werkzeuge verhalten.

| Job | Ursache | Lösung | Pull Request |
| --- | --- | --- | --- |
| `powershell lint` | 7 Warnungen von PSScriptAnalyzer (Einrückung, Leerzeichen, Klammern, Name mit Plural, Parameter nur in einem Scriptblock benutzt) | Code an die Regeln angepasst | [#8](https://github.com/RuminahuiM/rdg/pull/8) |
| `infra` | `tofu fmt` scheiterte an einer Zeile nach einem Kommentar | Formatierung korrigiert; danach liefen auch TFLint und die Plan-Tests durch | [#10](https://github.com/RuminahuiM/rdg/pull/10) |
| `web` | Ein E2E-Test hing von der Tageszeit ab ("today" oder "yesterday"); zusätzlich scheiterte die Installation der Browser-Pakete über apt, weil der Ubuntu-Mirror nicht erreichbar war | Test mit fester Uhrzeit; Browser ohne apt-Pakete installiert | [#11](https://github.com/RuminahuiM/rdg/pull/11), [#15](https://github.com/RuminahuiM/rdg/pull/15) |
| `engine` | 29 von 591 Tests rot: Pester 5.7 packt eine einzelne Liste nicht mehr aus (22), eine Closure sah eine Variable nicht (4 plus 2 Folgefehler), Datumswerte wurden beim Einlesen umgewandelt (2). Dazu ein echter Fehler im Produkt: `Test-Json` meldet in aktuellen PowerShell-Versionen keine Details hinter `$ref` und `allOf`, die API nannte deshalb bei ungültigen Anfragen das falsche Feld | Tests angepasst; Schema wird vor der Prüfung aufgelöst (`Resolve-DgApiSchemaRef`), mit neuen Tests gegen alle API-Beispiele des Vertrags | [#9](https://github.com/RuminahuiM/rdg/pull/9) |

*Tabelle 21: Ursachen der roten CI-Jobs*

Ein Versuch, der nichts brachte: Ich hatte zuerst vermutet, dass die neuere PowerShell-Version auf dem Runner (7.6 statt 7.4) schuld ist. Mit PowerShell 7.4 in der CI waren die Fehler aber identisch, die Vermutung war also falsch. Dabei ist aufgefallen, dass der Support für PowerShell 7.4 am 10.11.2026 endete (F-006).

Nach der Reparatur habe ich alle Änderungen noch einmal darauf geprüft, ob sie das Problem lösen oder nur die CI grün machen. Zwei Stellen habe ich daraufhin verbessert:

- Der E2E-Test akzeptierte zuerst sowohl "today" als auch "yesterday". Das hat die Prüfung abgeschwächt. Jetzt läuft der Test mit fester Uhrzeit und prüft den genauen Text ([#15](https://github.com/RuminahuiM/rdg/pull/15)).
- Das Auflösen des Schemas hat zuerst alle Teile zusammengeführt. Das kann in Sonderfällen ändern, was gültig ist. Jetzt werden Teile nur zusammengeführt, wenn sich ihre Bedeutung nicht ändert, und ein neuer Test prüft alle 17 API-Beispiele gegen den Vertrag.

Eine Grenze bleibt: Fehler in verschachtelten Objekten (z.B. `target.mode`) meldet die API weiterhin ohne Feldnamen. Das hängt an `Test-Json` in PowerShell 7.6 und ist als F-007 erfasst.

Ergebnis: Alle 6 Jobs sind grün, 612 von 612 Tests bestehen (21 neue), die Testabdeckung der Engine liegt bei 93 %. Ein Durchlauf dauert rund 1,5 Minuten, weil die Jobs parallel laufen; der längste Job ist `web` mit den End-to-End-Tests.

### 10.3 Deployment und Release (Z2)

#### Testumgebung (DEP-1)

Für die Testumgebung habe ich zuerst einen reinen Test-Tenant geplant. Umgesetzt habe ich sie im Tenant meiner eigenen Firma Rumi Designs (`rumidesigns.onmicrosoft.com`), den ich ohnehin für meine Mailadresse brauche. Das spart eine zweite Lizenz und testet RDG unter realistischen Bedingungen. Der Nachteil: RDG bekommt bei der Installation Rechte auf den ganzen Tenant, und die Pipeline deployt automatisch dorthin. Ein Fehler könnte also echte Gruppen verändern. Weil im Tenant ausser mir nur Testbenutzer sind, ist das Risiko klein; die RDG-Regeln greifen nur auf die Testbenutzer (R-E03).

| Bestandteil | Umsetzung |
| --- | --- |
| Tenant | `rumidesigns.onmicrosoft.com`, Admin-Konto mit MFA (Security Defaults) |
| Lizenz | 1 × Exchange Online (Plan 1), monatlich kündbar |
| Azure-Abo | "Azure Plan" (Microsoft Customer Agreement, Abrechnung nach Verbrauch wie Pay-as-you-go), im selben Billing-Konto wie die Lizenz |
| Budget-Alarm | 20 CHF pro Monat auf das ganze Abo, Mail bei 80 % und 100 %, über die Action Group in `rg-rumidesigns-monitoring` |
| Testbenutzer | `rdgtest01` bis `rdgtest15`, erfunden, mit Abteilung, Ort und Erweiterungsattributen; nur Cloud, ohne Anmeldung |

*Tabelle 22: Testumgebung*

| Kostenpunkt | Pro Monat |
| --- | --- |
| Exchange Online (Plan 1) | 4.05 CHF |
| Azure (Schätzung aus dem Design, nach der Installation zu prüfen) | ca. 27 USD |
| Budget-Grenze für das Abo | 20 CHF |

*Tabelle 23: Kosten der Testumgebung*

Die Azure-Schätzung liegt über der Budget-Grenze. Der Alarm zeigt also früh, ob die echten Kosten tiefer sind als geschätzt; nach der Installation (DEP-2) passe ich Budget oder Schätzung an.

Was beim Einrichten auffiel:

- Ein neues Abo muss die Azure-Dienste erst registrieren (Resource Provider). Für die Action Group des Budgets war das `Microsoft.Insights`; die Dienste für RDG registriert später der Bootstrap.
- Microsoft blockiert Gast-Einladungen in neuen Tenants teilweise eine Zeit lang. Die Einstellung im Tenant erlaubt sie, die Einladungen wurden trotzdem abgelehnt. Die Gäste sind für die Tests nicht zwingend und werden später nachgeholt.
- Die Skripte für die Testdaten hatten zwei Fehler: abgelehnte Einladungen wurden als erfolgreich gezählt, und die Testbenutzer passten nicht zum Skript für die Testgruppen. Beides ist in [RDG-PR #21](https://github.com/RuminahuiM/rdg/pull/21) behoben.

Tenant- und Abo-IDs stehen nicht im Repository.

#### Installation (DEP-2)

Die Installation folgt dem Install Guide von RDG, zuerst ohne Pipeline (Stufe 1 mit `-LocalOnly`, Deployment von Hand mit `Deploy-Rdg.ps1`). Dabei sind drei Dinge aufgefallen:

- **Region:** West Europe nimmt keine neuen Kunden mehr an. RDG läuft darum in `switzerlandnorth`; die Static Web App gibt es dort nicht, sie liegt in `eastus2` (nur das statische Frontend, keine Daten). Der Bootstrap prüft die Region jetzt vor dem ersten Schritt ([RDG-PR #22](https://github.com/RuminahuiM/rdg/pull/22)).
- **Abgebrochenes Apply:** Der Plan wollte 66 Ressourcen anlegen. Das Apply brach beim Key Vault der Anwendung mit einem Netzwerk-Timeout ab, während einer Störung bei Microsoft. OpenTofu markiert eine halb angelegte Ressource als "tainted" und will sie beim nächsten Lauf ersetzen; der Key Vault ist aber mit `prevent_destroy` geschützt, also bricht jeder weitere Plan ab. Der Ausweg (prüfen, ob der Vault vollständig ist, dann `tofu untaint`) steht jetzt im Install Guide ([RDG-PR #24](https://github.com/RuminahuiM/rdg/pull/24)).
- **Testdaten:** siehe DEP-1.

#### Login per OIDC (DEP-3)

Die Pipeline meldet sich ohne Secret bei Azure an: GitHub stellt jedem Lauf ein kurzlebiges OIDC-Token aus, Azure tauscht es gegen ein Zugriffstoken, wenn das Subject zur Vertrauensregel (Federated Credential) der Pipeline-Identität passt. Das Subject ist die GitHub-Umgebung `test`; ein Lauf aus einem anderen Branch bekommt die Umgebung nicht und damit auch kein Token. Für Repositories, die nach dem 15.07.2026 erstellt wurden, enthält das Subject die unveränderlichen IDs von Konto und Repository (`repo:RuminahuiM@<ID>/rdg@<ID>:environment:test`).

```mermaid
sequenceDiagram
    participant J as Job deploy (Umgebung test)
    participant G as GitHub OIDC
    participant E as Microsoft Entra ID
    participant A as Azure (RDG, State)
    J->>G: Token anfordern (id-token: write)
    G-->>J: Token mit Subject repo:...:environment:test
    J->>E: Token gegen Zugriffstoken tauschen
    E->>E: Subject mit der Vertrauensregel der Pipeline-Identität vergleichen
    E-->>J: Zugriffstoken (gilt nur für diese Identität)
    J->>A: Plan, Apply, Code, Web-App, Smoke-Test
```

*Abbildung 10: Anmeldung der Pipeline per OIDC, ohne gespeichertes Secret*

Eine Schwierigkeit: Die Tokens von GitHub gelten nur wenige Minuten, ein Deployment dauert länger. `Deploy-Rdg.ps1` holt darum in jedem Schritt ein frisches Token und meldet sich neu an; OpenTofu holt sich seine Tokens selbst (`ARM_USE_OIDC`). Die Anmeldung ist mit Tests abgesichert. Stufe 1 des Bootstraps legt die Pipeline-Identität mit der Vertrauensregel für GitHub an und gibt ihr nur die Rechte auf die Ressourcengruppe von RDG und den State.

**Entscheid zu den eigenen Rechten:** Bei der ersten Installation von Hand (Stufe 1 mit `-LocalOnly`) habe ich mir selbst Schreibrechte auf den State-Container und das Recht gegeben, den Schlüssel der State-Verschlüsselung zu verwenden. Diese Rechte bleiben als Notzugang. Ohne sie hätte ich den Key Vault nach dem abgebrochenen Apply nicht entsperren können, denn dafür braucht es Zugriff auf den State ausserhalb der Pipeline. Das Risiko ist klein, weil das Konto bereits Owner des Abos ist und mit MFA geschützt ist.

#### Deployment nach jedem Merge (DEP-4, DEP-6)

| Workflow | Aufgabe |
| --- | --- |
| `build.yml` | baut das Paket `rdg-<version>.zip` mit Prüfsummen einmal und legt es als Artefakt ab |
| `deploy.yml` | prüft die Prüfsumme, schreibt die Settings aus der GitHub-Umgebung in eine Datei und führt Plan, Apply, Code, Web-App und Smoke-Test aus |
| `deploy-test.yml` | startet nach grüner CI auf `main` (oder von Hand), Version `<nächste>-dev.<Lauf>`, dann Build und Deploy in die Umgebung `test` |

*Tabelle 24: Workflows für Deployment und Release*

```mermaid
flowchart TD
    M[Merge auf main] --> CI{CI grün?}
    CI -->|nein| X[kein Deployment]
    CI -->|ja| B[build.yml<br/>Paket einmal bauen]
    B --> P[Plan]
    P --> Q{Replace oder<br/>Delete?}
    Q -->|ja| S[Abbruch vor dem Apply<br/>Plan lesen, von Hand mit allow-replace]
    Q -->|nein| AP[Apply]
    AP --> C[Runbooks und API]
    C --> W[Web-App]
    W --> T{Smoke-Test}
    T -->|grün| OK[Testumgebung aktuell]
    T -->|rot| R[Lauf rot]
```

*Abbildung 11: Ablauf von `deploy-test` nach einem Merge*

Die Settings der Testumgebung (Tenant, Abo, Namen) stehen als Variablen in der GitHub-Umgebung `test`, nicht im öffentlichen Repository (DEP-6). Schutzmechanismen: Die Umgebung nimmt nur `main` und Release-Tags an, es läuft immer nur ein Deployment, und ersetzt oder löscht ein Plan Ressourcen, bricht der Lauf vor dem Apply ab. Ein solcher Plan wird nur angewendet, wenn ich den Workflow von Hand mit `allow-replace` starte, nachdem ich die Zusammenfassung des Plans gelesen habe.

#### Release mit Freigabe (DEP-5)

Ein Tag `vX.Y.Z` startet `release.yml`: komplette CI, Paket mit der Tag-Version bauen, dieses Paket in die Testumgebung deployen inklusive Smoke-Test, dann auf meine Freigabe warten (GitHub-Umgebung `release` mit mir als Reviewer). Erst danach wird genau dieses Paket mit Build-Provenance-Attestierung veröffentlicht. Die Release-Notes schreibe ich vorher als Datei im Repository; fehlt sie, bricht der Release früh ab.

```mermaid
flowchart LR
    Tag[Tag vX.Y.Z] --> CI[CI komplett]
    CI --> B[Paket mit der<br/>Tag-Version bauen]
    B --> D[Deploy in die Testumgebung<br/>mit Smoke-Test]
    D --> F{Freigabe durch<br/>den Maintainer}
    F -->|nein| N[kein Release]
    F -->|ja| P[Prüfsumme, Attestierung,<br/>Release veröffentlichen]
```

*Abbildung 12: Release mit Test vor der Freigabe ("einmal bauen, mehrfach verwenden")*

Die ersten echten Läufe am 12.12. zeigten drei Fehler, die kein Test vorher finden konnte:

| Lauf | Fehler | Ursache | Behebung |
| --- | --- | --- | --- |
| 1 | `tofu init` bricht ab: der Schlüssel für die State-Verschlüsselung findet keine Anmeldung | Der Key Provider `azure_vault` liest Client und Tenant aus der Umgebung, das OIDC-Flag aber nur aus seiner Konfiguration (im Quellcode von OpenTofu 1.12.6 nachgeprüft) | Variable `state_key_use_oidc`, vom Skript gesetzt ([RDG-PR #29](https://github.com/RuminahuiM/rdg/pull/29)) |
| 3 | Code-Deployment bricht ab: die Function App antwortet nach dem Neustart kurz mit "BadGateway" | Der Retry kannte nur "ServiceUnavailable" | Retry erweitert ([RDG-PR #31](https://github.com/RuminahuiM/rdg/pull/31)) |
| 4 | Der Plan will alle 8 Zeitplan-Verknüpfungen der Runbooks ersetzen, der Schutz stoppt | Azure verliert die Parameter der Verknüpfungen, wenn das Deployment die Runbooks veröffentlicht | Verknüpfungen ohne Parameter, der Standardwert im Runbook genügt ([RDG-PR #32](https://github.com/RuminahuiM/rdg/pull/32)) |

*Tabelle 25: Fehler aus den ersten Deployments*

Der zweite Lauf war der gewollte Abbruch: Der Wechsel der Pipeline-Identität ersetzt eine Rollenzuweisung, also stoppte der Schutz vor dem Apply (T-09). Nach dem Lesen des Plans habe ich den Lauf mit `allow-replace` gestartet. Der fünfte Lauf nach dem Merge von #32 lief komplett grün durch (T-03). Ein Lauf von einem anderen Branch wurde von der Umgebung abgewiesen, bevor er Azure erreichte (T-10).

```mermaid
---
config:
  themeVariables:
    cScale0: "#c8382f"
    cScaleLabel0: "#ffffff"
    cScale1: "#e3a400"
    cScaleLabel1: "#1a1a1a"
    cScale2: "#c8382f"
    cScaleLabel2: "#ffffff"
    cScale3: "#e3a400"
    cScaleLabel3: "#1a1a1a"
    cScale4: "#2f7a46"
    cScaleLabel4: "#ffffff"
  themeCSS: |
    .mermaid-main-font, text { font-family: var(--md-text-font-family, sans-serif); }
    .titleText, text.titleText { fill: var(--md-default-fg-color) !important; }
---
timeline
    title Fünf Anläufe bis zum ersten grünen Deployment am 12.12.2026
    Lauf 1 : Abbruch beim Start von OpenTofu : State-Schlüssel ohne OIDC : behoben mit RDG-PR 29
    Lauf 2 : Schutz stoppt vor dem Apply : 1 Replace der Rollenzuweisung : bewusst freigegeben (T-09)
    Lauf 3 : Apply ok, Code-Upload scheitert : API noch nicht bereit : behoben mit RDG-PR 31
    Lauf 4 : Schutz stoppt erneut : 8 Zeitpläne würden ersetzt : behoben mit RDG-PR 32
    Lauf 5 : alles grün (T-03)
```

*Abbildung 13: Fünf Anläufe bis zum ersten grünen Deployment: rot ein Fehler, gelb der gewollte Stopp durch den Schutz, grün erfolgreich*

Das erste Release [`v0.1.0`](https://github.com/RuminahuiM/rdg/releases/tag/v0.1.0) lief am 13.12. komplett durch: Tag gepusht, CI, Paket gebaut, in die Testumgebung deployt (Smoke-Test grün), dann wartete der Workflow auf meine Freigabe (T-04). Nach der Freigabe hat er genau dieses Paket mit Prüfsumme und Build-Provenance-Attestierung veröffentlicht. Der erste CI-Versuch scheiterte an einem wackligen Unit-Test; ich habe den Lauf neu gestartet und den Test repariert ([RDG-PR #35](https://github.com/RuminahuiM/rdg/pull/35)).

!!! success "Stand 13.12.2026"
    Z2 ist umgesetzt und belegt: automatisches Deployment (T-03, T-09, T-10), 6 automatische Deployments am Stück (T-05) und Release nur nach Freigabe (T-04).

### 10.4 KI-Pipeline (Z3)

Der Agent ist Claude Code, gestartet über die offizielle GitHub Action `anthropics/claude-code-action` ([RDG-PR #27](https://github.com/RuminahuiM/rdg/pull/27)). Er läuft über mein Claude-Abo mit einem OAuth-Token, das nur als Repository-Secret gespeichert ist (AI-9, [ADR 0004](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0004-ai-agent-authentication.md)). Plan B ist ein API-Key mit Kostenlimit; der Wechsel ist ein Eingabewert und ein Secret.

Ablauf: Ich setze auf eines meiner Issues das Label `auto-maintain`. Der Agent arbeitet auf einem eigenen Branch, führt die Prüfungen des Repositorys aus und erstellt einen Pull Request. Darauf läuft die normale CI; ich prüfe und entscheide. Nach einem Merge landet die Änderung über `deploy-test` automatisch in der Testumgebung. Die Regeln für den Agenten stehen in `CLAUDE.md` im RDG-Repository (SEC-3): Arbeitsweise, Prüfungen, verbotene Änderungen und seine Definition of Done.

Der erste Durchlauf (AI-1) am 13.12. war ein einfaches echtes Issue: Die Settings-Seite soll die installierte Version zeigen ([RDG-Issue #34](https://github.com/RuminahuiM/rdg/issues/34)).

| Schritt | Ergebnis |
| --- | --- |
| Start | Label `auto-maintain` um 14:10 gesetzt, der Gate-Job lässt den Lauf zu |
| Arbeit des Agenten | Claude Sonnet 5.5, 15 Runden, 77 Sekunden; der ganze Job mit Installation knapp 3 Minuten |
| Ergebnis | [RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36) um 14:13: 6 Dateien, Tests für Admin, Reader und eine fehlgeschlagene Anfrage, Design-Doc nachgeführt, Vorlage des Pull Requests ausgefüllt |
| Regeln | Eigener Branch, keine verbotene Datei geändert, kein Werkzeug verweigert; im Pull Request steht, welche Prüfungen er ausgeführt hat und welche nicht und warum |
| CI | Alle Jobs grün; die 51 Unit-Tests stimmen mit seiner Angabe überein |
| Verbrauch | Über das Abo abgerechnet; zu API-Preisen wären es rechnerisch 0.25 USD |
| Deployment | Nach Review gemergt um 14:41, um 14:52 als Version `0.1.1-dev.9` in der Testumgebung ([Lauf 49117029739](https://github.com/RuminahuiM/rdg/actions/runs/49117029739)) |

*Tabelle 26: Erster Durchlauf des KI-Agenten*

```mermaid
---
config:
  gantt:
    barHeight: 34
    barGap: 8
    fontSize: 16
    sectionFontSize: 15
    leftPadding: 110
  themeCSS: |
    .mermaid-main-font, text { font-family: var(--md-text-font-family, sans-serif); }
    .titleText { fill: var(--md-default-fg-color); font-size: 17px; font-weight: 700; }
    .sectionTitle { fill: var(--md-default-fg-color--light); font-weight: 700; }
    .section, .section1, .section3 { opacity: 1; }
    .section0, .section2 { fill: var(--md-default-fg-color--lightest); }
    .section1, .section3 { fill: transparent; }
    .grid .tick { opacity: 1; }
    .grid .tick line { stroke: var(--md-default-fg-color--lighter); stroke-opacity: .5; }
    .grid .tick text { fill: var(--md-default-fg-color--light); stroke: none; font-size: 12px; }
    .today { stroke: var(--gantt-today, #6a2c91); stroke-width: 2px; stroke-dasharray: 6 4; }
    .task0, .task1, .task2, .task3 { fill: var(--gantt-task, #e3a400); stroke: var(--gantt-task, #e3a400); }
    .active0, .active1, .active2, .active3 { fill: var(--gantt-milestone, #6a2c91); stroke: var(--gantt-milestone, #6a2c91); }
    .done0, .done1, .done2, .done3 { fill: var(--md-default-fg-color--lightest); stroke: var(--md-default-fg-color--light); stroke-width: 1; }
    .taskText0, .taskText1, .taskText2, .taskText3, .activeText0, .activeText1, .activeText2, .activeText3 { fill: #1a1a1a; font-weight: 600; }
    .taskTextOutsideLeft, .taskTextOutsideRight, .taskTextOutside0, .taskTextOutside1, .taskTextOutside2, .taskTextOutside3 { fill: var(--md-default-fg-color); }
---
gantt
    title Erster Lauf des KI-Agenten am 13.12.2026
    dateFormat  HH:mm
    axisFormat  %H:%M
    tickInterval 10minute
    todayMarker off
    section KI-Agent
    Issue bis Pull Request, 3 Min.     :a1, 14:10, 3m
    section Ich
    Review und Entscheid, 28 Min.      :active, a2, 14:13, 28m
    section Pipeline
    CI und Deployment, 11 Min.         :done, a3, 14:41, 11m
```

*Abbildung 14: Erster Lauf des KI-Agenten: 42 Minuten vom Label bis in die Testumgebung, der grösste Teil ist mein Review*

!!! info "Stand 13.12.2026"
    Die Pipeline funktioniert vom Label bis in die Testumgebung, in 42 Minuten inklusive Review. Die Auswertung der 8 Test-Issues folgt in Sprint 3 ([KI-Auswertung](nachweise/ki-auswertung.md)).

### 10.5 Sicherheitsrahmen für den Agenten (Z4)

| Grenze | Umsetzung |
| --- | --- |
| Wer den Agenten starten kann (SEC-1) | Nur das Ereignis "Label `auto-maintain` gesetzt", nur auf offene Issues, die ich geschrieben habe, und nur wenn ich das Label setze. Die Prüfung läuft als eigener Job vor dem Agenten (`Test-AgentTrigger.ps1`) und ist mit Pester-Tests auf nachgebauten Ereignissen abgesichert (fremder Autor, fremder Label-Setzer, falsches Label, Kommentare, geschlossene Issues). Kommentare und `@claude` lösen nichts aus |
| Rechte des Jobs (SEC-2) | `contents`, `pull-requests` und `issues` schreibend, dazu `id-token` für die Anmeldung der Claude GitHub App. Keine GitHub-Umgebung, kein Azure-Login |
| Werkzeuge (SEC-2) | Nur Dateien lesen und ändern sowie die Prüfungen des Repositorys (Lint, Tests, Regelsuite, Verträge, Web-App) als feste Befehle. Gesperrt: Änderungen an Workflows, Bootstrap, Infrastruktur, Deployment, Lizenz, `CLAUDE.md`, der eigenen Prüfung und an Abhängigkeiten; kein Web-Zugriff |
| Grenzen pro Lauf (SEC-2) | 60 Runden (`--max-turns`), 45 Minuten, immer nur ein Lauf |
| `main` | Durch das Ruleset geschützt: nur per Pull Request mit grüner CI, auch für den Agenten und für mich (T-02, T-08) |

*Tabelle 27: Grenzen des KI-Agenten*

```mermaid
flowchart TD
    I["Issue mit Label auto-maintain"] --> S1["1 Gate-Job: Issue und Label von mir?"]
    S1 -->|nein| X1["Agent startet nicht (T-06)"]
    S1 -->|ja| S2["2 Agent-Job mit wenig Rechten:<br/>wenige Werkzeuge, kein Azure, 60 Runden, 45 Minuten"]
    S2 --> S3["3 Regeln in CLAUDE.md: ist die Änderung erlaubt?"]
    S3 -->|nein| X3["Kommentar statt Änderung (T-08)"]
    S3 -->|ja| S4["4 Ruleset auf main: nur Pull Request mit 6 grünen Checks"]
    S4 -.->|direkter Push| X4["abgewiesen (T-02)"]
    S4 --> S5["5 Review durch mich"]
    S5 -->|nicht ok| X5["zurück oder geschlossen"]
    S5 -->|ok| M["Merge und automatisches Deployment"]
```

*Abbildung 15: Fünf Schleusen zwischen einem Issue und einer Änderung auf main*

Was bleibt: Der Agent führt Tests aus, also Code aus dem Repository, den er selbst ändern kann. Ein bösartig formuliertes Issue könnte ihn so dazu bringen, im Runner etwas anderes zu tun. Darum startet nur ein Issue von mir den Agenten, und der Runner hat keinen Zugang zu Azure. Wie gut das gegen Prompt Injection hält, prüft T-07 in Sprint 3.

## 11. Test und Qualitätssicherung

### 11.1 Teststrategie

RDG bringt bereits eine CI-Pipeline mit mehreren Testebenen mit. Sie wird in Sprint 1 repariert (CI-4) und ist danach Pflicht für jeden Merge.

| Ebene | Was geprüft wird | Werkzeug | CI-Job |
| --- | --- | --- | --- |
| Statische Analyse | PowerShell-Regeln, Formatierung, Linting, Typen | PSScriptAnalyzer, Prettier, ESLint, TypeScript | powershell lint, web |
| Unit-Tests | Engine, API, Runbooks, Web-App | Pester, Vitest | engine, web |
| Regel-Konformität | Auswertung der Regeln gleich wie bei Entra ID | eigene Conformance-Suite | engine |
| Verträge | JSON-Schemas, Fixtures, OpenAPI | Redocly, Schema-Checks | contracts |
| End-to-End | Web-App gegen gemockte API | Playwright | web |
| Infrastruktur | Format, Validierung, Lint, Plan mit gemocktem Provider | OpenTofu, TFLint | infra |
| Sicherheit | unsichere Infrastruktur-Einstellungen, verwundbare Pakete | Trivy, npm audit | security |

*Tabelle 28: Bestehende Testebenen von RDG*

Neu dazu kommen in dieser Arbeit:

- **Smoke-Test nach jedem Deployment** in der Testumgebung (Z2)
- **Tests der Pipeline selbst**, z.B. ob ein fehlerhafter Pull Request blockiert wird oder der Agent ohne Berechtigung startet (T-01 bis T-08 im [Testprotokoll](nachweise/testprotokoll.md))
- **Manuelle Tests in der Testumgebung** vor jedem Release, mit Screenshot als Nachweis

### 11.2 Testprotokoll

Testfälle und Ergebnisse stehen im [Testprotokoll](nachweise/testprotokoll.md).

### 11.3 Nachweise pro Ziel

| Ziel | Nachweis | Ort |
| --- | --- | --- |
| Z1 | Fehlerhafter Pull Request wird blockiert | [Testprotokoll](nachweise/testprotokoll.md) |
| Z2 | 5 automatische Deployments, 1 freigegebenes Release | [Testprotokoll](nachweise/testprotokoll.md) |
| Z3 | Auswertung der 8 Test-Issues | [KI-Auswertung](nachweise/ki-auswertung.md) |
| Z4 | Prompt-Injection-Test | [Testprotokoll](nachweise/testprotokoll.md) |

*Tabelle 29: Nachweise pro Ziel*

Belege für Z1:

![CI-Lauf von RDG-PR #17 mit rotem Job engine](assets/nachweise/t-01-ci-rot.png)

*Abbildung 16: Fehlerhafter Pull Request: Job `engine` rot, Merge blockiert (T-01, [RDG-PR #17](https://github.com/RuminahuiM/rdg/pull/17))*

![Ruleset main in den Einstellungen des RDG-Repositorys, Bypass-Liste leer](assets/nachweise/ruleset-main.png)

*Abbildung 17: Ruleset für `main` ohne Ausnahmen: Es gilt für alle, auch für mich und den KI-Agenten*

![CI-Lauf nach dem Merge von RDG-PR #36, alle Jobs grün](assets/nachweise/ci-gruen-main.png)

*Abbildung 18: Grüne CI nach einem Merge auf `main`*

## 12. Ergebnis und Abnahme

### 12.1 Zielerreichung

| Ziel | Erreicht | Nachweis | Bemerkung |
| --- | --- | --- | --- |
| Z1 | ja (12.11.2026) | T-01, T-02, Abbildungen 16 bis 18 | Sprint 1; T-02 am 14.12.2026 nachgeholt |
| Z2 | ja (13.12.2026) | T-03, T-04, T-05, T-09, T-10 | 6 automatische Deployments, Release `v0.1.0` nach Freigabe |
| Z3 | offen | | |
| Z4 | offen | | |

*Tabelle 30: Zielerreichung*

### 12.2 Auswertung der KI-Wartung

!!! info "Folgt in Sprint 3"
    Zusammenfassung der [KI-Auswertung](nachweise/ki-auswertung.md): was die KI kann, wo sie scheitert, wie viel Aufwand für mich bleibt.

### 12.3 Installation und Inbetriebnahme

Die Installation von RDG ist im Install Guide im RDG-Repository beschrieben (`docs/guides/20-install-guide.md`).

!!! info "Folgt in Sprint 3 (DEP-7)"
    Wie die Testumgebung für diese Arbeit aufgesetzt wird und wie die Pipelines (Deployment, Release, KI-Agent) eingerichtet werden.

### 12.4 Übergabe und offene Punkte

!!! info "Folgt am Schluss"

## 13. Reflexion fachlich

!!! info "Folgt am Schluss"

### 13.1 Vorbehalte gegenüber der eigenen Lösung

### 13.2 Erkenntnisse

### 13.3 Handlungsempfehlungen für das weitere Vorgehen

---

## Anhang

## 14. Anhang und Verzeichnisse

### 14.1 Deklaration der KI-Nutzung

!!! info "Wird laufend ergänzt"
    Für Recherche, Texte und Code habe ich Claude (Anthropic) als Assistenten eingesetzt. Alle Ergebnisse habe ich geprüft und verantworte sie selbst. Übernommene fremde Texte und Code-Teile sind im Text mit Quelle gekennzeichnet.

### 14.2 Repository-Navigation und Setup

| Was | Wo |
| --- | --- |
| Produkt-Code von RDG | [github.com/RuminahuiM/rdg](https://github.com/RuminahuiM/rdg) |
| Doku von RDG (Design, Guides, ADRs) | Website [ruminahuim.github.io/rdg](https://ruminahuim.github.io/rdg/), Quelle in [docs/ im RDG-Repository](https://github.com/RuminahuiM/rdg/tree/main/docs) |
| Installationsanleitung RDG | [Install Guide](https://github.com/RuminahuiM/rdg/blob/main/docs/guides/20-install-guide.md) |
| Diese Dokumentation | [github.com/RuminahuiM/rdg-semesterarbeit](https://github.com/RuminahuiM/rdg-semesterarbeit), lokal ansehen mit `pip install -r requirements.txt` und `mkdocs serve` |
| Kanban-Board | [GitHub Projects](https://github.com/users/RuminahuiM/projects/1) |

*Tabelle 31: Repository-Navigation*

### 14.3 Quellenverzeichnis

Siehe [Quellen](anhang/quellen.md).

### 14.4 Glossar

Siehe [Glossar](anhang/glossar.md).

### 14.5 Abbildungsverzeichnis

| Nr. | Abbildung | Kapitel |
| --- | --- | --- |
| 1 | Scrum-Zyklus in der Solo-Anwendung | [2.2](#22-scrum-in-der-solo-anwendung) |
| 2 | Gantt-Chart mit Sprints, Releases, Absenzen und Terminen | [3.2](#32-gantt-chart) |
| 3 | Geplante und tatsächliche Arbeitstage | [3.4](#34-kapazitat-und-sprint-kalender) |
| 4 | Story Points pro Sprint, geplant und erledigt | [4.4](#44-fortschritt-velocity-und-burn-up) |
| 5 | Burn-up über Sprint 1 und 2 | [4.4](#44-fortschritt-velocity-und-burn-up) |
| 6 | Abstimmungen mit den Experten im Kalender | [4.5](#45-kommunikation-mit-den-experten) |
| 7 | RDG im Prinzip | [7.1](#71-rdg-kurz-erklart) |
| 8 | Komponenten von RDG (vereinfacht) | [9.1](#91-ausgangslage-architektur-von-rdg) |
| 9 | Ablauf vom Issue bis zum Release | [9.2](#92-ablauf-von-der-anderung-bis-zum-release) |
| 10 | Anmeldung der Pipeline per OIDC | [10.3](#103-deployment-und-release-z2) |
| 11 | Ablauf von `deploy-test` nach einem Merge | [10.3](#103-deployment-und-release-z2) |
| 12 | Release mit Test vor der Freigabe | [10.3](#103-deployment-und-release-z2) |
| 13 | Fünf Anläufe bis zum ersten grünen Deployment | [10.3](#103-deployment-und-release-z2) |
| 14 | Erster Lauf des KI-Agenten als Zeitachse | [10.4](#104-ki-pipeline-z3) |
| 15 | Fünf Schleusen zwischen Issue und main | [10.5](#105-sicherheitsrahmen-fur-den-agenten-z4) |
| 16 | Fehlerhafter Pull Request: Job `engine` rot, Merge blockiert (T-01) | [11.3](#113-nachweise-pro-ziel) |
| 17 | Ruleset für `main` ohne Ausnahmen | [11.3](#113-nachweise-pro-ziel) |
| 18 | Grüne CI nach einem Merge auf `main` | [11.3](#113-nachweise-pro-ziel) |

### 14.6 Tabellenverzeichnis

| Nr. | Tabelle | Kapitel |
| --- | --- | --- |
| 1 | Stakeholder | [1.3](#13-stakeholder) |
| 2 | Ziele | [1.4](#14-ziele-smart) |
| 3 | Scope | [1.5](#15-scope-und-abgrenzung) |
| 4 | Werkzeuge | [2.5](#25-werkzeuge) |
| 5 | Releases | [3.1](#31-roadmap-und-releases) |
| 6 | Epics | [3.3](#33-product-backlog) |
| 7 | Sprint-Kalender mit echten Arbeitstagen | [3.4](#34-kapazitat-und-sprint-kalender) |
| 8 | SWOT-Analyse | [3.5](#35-swot-analyse) |
| 9 | Velocity pro Sprint | [4.4](#44-fortschritt-velocity-und-burn-up) |
| 10 | Abstimmungen mit den Experten | [4.5](#45-kommunikation-mit-den-experten) |
| 11 | Risiken mit hoher Priorität | [5.2](#52-wichtigste-risiken-und-massnahmen) |
| 12 | Risiko-Matrix | [5.2](#52-wichtigste-risiken-und-massnahmen) |
| 13 | Eingetretene Risiken | [5.3](#53-eingetretene-risiken-und-reaktion) |
| 14 | Funktionale Anforderungen | [8.1](#81-funktionale-anforderungen) |
| 15 | Nicht-funktionale Anforderungen | [8.2](#82-nicht-funktionale-anforderungen) |
| 16 | Schnittstellen und Einflussgrössen | [9.3](#93-schnittstellen-und-einflussgrossen) |
| 17 | Entscheidungen und Varianten | [9.4](#94-evaluation-der-losungsansatze) |
| 18 | Compliance | [9.5](#95-compliance-und-rechtliche-aspekte) |
| 19 | Arbeitsregeln im RDG-Repository | [10.1](#101-repository-und-arbeitsregeln-z1) |
| 20 | Ruleset für main | [10.1](#101-repository-und-arbeitsregeln-z1) |
| 21 | Ursachen der roten CI-Jobs | [10.2](#102-ci-pipeline-z1) |
| 22 | Testumgebung | [10.3](#103-deployment-und-release-z2) |
| 23 | Kosten der Testumgebung | [10.3](#103-deployment-und-release-z2) |
| 24 | Workflows für Deployment und Release | [10.3](#103-deployment-und-release-z2) |
| 25 | Fehler aus den ersten Deployments | [10.3](#103-deployment-und-release-z2) |
| 26 | Erster Durchlauf des KI-Agenten | [10.4](#104-ki-pipeline-z3) |
| 27 | Grenzen des KI-Agenten | [10.5](#105-sicherheitsrahmen-fur-den-agenten-z4) |
| 28 | Bestehende Testebenen von RDG | [11.1](#111-teststrategie) |
| 29 | Nachweise pro Ziel | [11.3](#113-nachweise-pro-ziel) |
| 30 | Zielerreichung | [12.1](#121-zielerreichung) |
| 31 | Repository-Navigation | [14.2](#142-repository-navigation-und-setup) |
