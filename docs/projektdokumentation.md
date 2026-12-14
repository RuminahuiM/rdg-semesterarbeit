# Projektdokumentation

| | |
| :--- | :--- |
| Titel der Semesterarbeit | RDG als DevOps-Projekt mit KI-Wartung: Eine Pipeline, die GitHub-Issues selbst löst |
| Name | Dodoe Rumiñahui Mannale |
| Studiengang | Dipl. Informatiker/in HF, ITCNE25, TBZ |
| Semester / Abgabe | Semester 4 / 27.01.2027 |
| Themenfelder | Projektmanagement, DevOps |

**Teil A** (Kapitel 1 bis 6) zeigt, wie ich das Projekt geplant und gesteuert habe. **Teil B** (Kapitel 7 bis 13) zeigt, was ich gebaut habe und warum. Jedes Kapitel beginnt mit "Kurz gesagt". Wer nur das liest und die Grafiken anschaut, versteht das Projekt. Die Details zur Umsetzung stehen in den [Nachweisen](nachweise/umsetzung-details.md).

!!! info "Stand 14.12.2026, Ende Sprint 2"
    Kapitel 1 bis 5 und Teil B bis zum ersten Lauf des KI-Agenten sind ausgefüllt. Kapitel mit "Folgt" ergänze ich im genannten Sprint.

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
    Eine halbe Seite: Ausgangslage, Vorgehen, Ergebnis pro Ziel, Fazit der KI-Auswertung.

---

## Teil A: Projektmanagement

## 1. Einleitung

!!! abstract "Kurz gesagt"
    RDG ist ein Tool, das Gruppen in Microsoft 365 nach Regeln füllt. Ich mache daraus ein Open-Source-Projekt, das möglichst wenig Wartung von Hand braucht, und teste, wie gut ein KI-Agent dabei hilft.

### 1.1 Ausgangslage und Problemstellung

Microsoft 365 kennt dynamische Gruppen: Sie füllen sich selbst nach einer Regel, zum Beispiel "alle aus der Abteilung Verkauf". An vielen Stellen lassen sie sich aber nicht verwenden. Darum habe ich bei meiner Arbeit RDG (Real Dynamic Groups) gebaut. RDG wertet die Regel selbst aus und schreibt echte Mitglieder in eine normale Gruppe.

![RDG im Prinzip](assets/diagrams/rdg-prinzip.svg)

*Abbildung 1: RDG im Prinzip: dieselbe Regel, aber echte Mitglieder statt einer dynamischen Gruppe*

RDG ist bisher ein MVP und läuft beim ersten Anwender. Die Pipelines sind nie richtig getestet, das Deployment mache ich von Hand. Ich verlasse die Firma bald, danach pflegt niemand RDG weiter. Darum soll RDG ein Open-Source-Projekt werden, das sich möglichst selbst pflegt.

### 1.2 Project Summary

!!! info "Stand 14.12.2026"
    Ergebnis der KI-Auswertung und Fazit folgen am Schluss.

In dieser Arbeit mache ich aus dem MVP von RDG ein sauberes DevOps-Projekt und prüfe danach, wie gut ein KI-Agent bei der Wartung hilft. Ich arbeite mit Scrum in drei Sprints. Code, Board, Pipelines und diese Doku liegen auf GitHub, die Testumgebung in Azure, der KI-Agent ist Claude Code.

<div class="grid cards" markdown>

-   **Z1 Sauberes DevOps-Projekt**

    **Erreicht** am 12.11.2026: Merge nur per Pull Request mit grüner CI

-   **Z2 Automatisches Deployment**

    **Erreicht** am 13.12.2026: jeder Merge landet in der Testumgebung, `v0.1.0` erst nach meiner Freigabe

-   **Z3 KI-Wartung als Versuch**

    **Läuft:** erstes Issue in 42 Minuten bis in die Testumgebung, 8 Test-Issues folgen in Sprint 3

-   **Z4 Die KI bleibt eingeschränkt**

    **Läuft:** fünf Schleusen umgesetzt, der Prompt-Injection-Test folgt in Sprint 3

</div>

### 1.3 Stakeholder

![Stakeholder](assets/diagrams/stakeholder.svg)

*Abbildung 2: Stakeholder und ihre Interessen*

### 1.4 Ziele (SMART)

Alle vier Ziele haben die Priorität Must.

| Ziel | Was | Messgrösse (Nachweis) | Termin |
| --- | --- | --- | --- |
| Z1 | Sauberes DevOps-Projekt: Branching-Strategie, Board, SemVer, Merge nur per Pull Request mit grüner CI | Ein absichtlich fehlerhafter Pull Request wird blockiert | 16.11.2026 |
| Z2 | Automatisches Deployment in die Testumgebung mit Smoke-Test, Release-Freigabe von Hand | Mindestens 5 automatische Deployments, mindestens ein freigegebenes Release | 14.12.2026 |
| Z3 | KI-Wartung als Versuch mit vier Issue-Arten | Auswertung von 8 Test-Issues: Ergebnis, eigener Aufwand, Dauer, Kosten | 22.01.2027 |
| Z4 | Die KI bleibt eingeschränkt: nur Pull Requests, kein Zugriff auf Umgebungen, nur meine Issues | Ein Prompt-Injection-Test führt zu keiner unerlaubten Aktion | 22.01.2027 |

*Tabelle 1: Ziele*

### 1.5 Scope und Abgrenzung

| In Scope | Out of Scope |
| --- | --- |
| RDG als DevOps-Projekt: Repository, Regeln, Tests, Doku | Neue Funktionen von RDG |
| Alle Pipelines (CI, Deployment, Release) | Kubernetes (Ausnahme, abgesprochen am 21.10.2026) |
| KI-Pipeline für vier Issue-Arten mit Auswertung | Weitere Issue-Arten, KI-Helfer in der Web-App |
| Testumgebung im eigenen Tenant | Änderungen beim ersten Anwender |

*Tabelle 2: Scope*

## 2. Projektmethodik

!!! abstract "Kurz gesagt"
    Ich arbeite mit Scrum, obwohl ich allein bin, weil ich agiles Arbeiten üben will. Die drei Besprechungen der TBZ sind die Enden der Sprints. Jede Story ist ein Issue mit Akzeptanzkriterien.

### 2.1 Warum Scrum

In DevOps-Teams ist Scrum üblich, darum wende ich es so realistisch wie möglich an. Für eine Person allein ist es nicht die praktischste Wahl: Rollen und Events sind für Teams gedacht, ein einfaches Kanban hätte wohl gereicht. Ich nehme den Mehraufwand bewusst in Kauf und prüfe in den Retrospektiven, was allein trägt (Kapitel 6.1).

### 2.2 Scrum in der Solo-Anwendung

Ich bin Product Owner, Scrum Master und Developer in einem. Wie ich Events und Artefakte allein handhabe, steht im [Scrum-Setup](projekt/scrum-setup.md).

![Scrum-Zyklus](assets/diagrams/scrum-zyklus.svg)

*Abbildung 3: Scrum-Zyklus in der Solo-Anwendung*

### 2.3 Stories, Schätzung und Werkzeuge

- **Stories:** Jede Story ist ein Issue mit Akzeptanzkriterien als Checkliste. Sie kommt erst in einen Sprint, wenn sie die Definition of Ready erfüllt, und ist erst fertig, wenn sie die Definition of Done erfüllt ([Scrum-Setup](projekt/scrum-setup.md#definition-of-ready)).
- **Schätzung und Priorität:** Story Points nach Fibonacci, Priorität nach MoSCoW.
- **Werkzeuge:** GitHub Projects als Board, GitHub für Code, Pipelines und Doku, MS Teams für die Experten. Wie die Werkzeuge zusammenspielen, zeigt [Abbildung 13](#92-gesamtbild-github-azure-und-ki-agent).

### 2.4 Arbeiten mit KI-Unterstützung

KI kommt in dieser Arbeit zweimal vor: als **Gegenstand** (ein Agent bearbeitet Issues, Z3 und Z4) und als **Assistent** bei meiner Arbeit (Planen, Recherchieren, Schreiben, Programmieren). Für den Assistenten gilt: Ich prüfe alles selbst, Code läuft wie jeder andere über Pull Request und CI, und ich verantworte, was ich abgebe ([Deklaration](#141-deklaration-der-ki-nutzung)). Um den Effekt zu messen, vergleiche ich pro Sprint die geschätzte mit der tatsächlichen Zeit (Kapitel 4.4).

## 3. Planung

!!! abstract "Kurz gesagt"
    Drei Sprints, drei Releases: MVP, MLP und MMP. Ab dem 09.01.2027 kommen keine neuen Funktionen mehr dazu. Seit Sprint 3 arbeite ich in wenigen langen Blöcken.

### 3.1 Roadmap und Gantt-Chart

![Gantt-Chart](assets/diagrams/roadmap.svg)

*Abbildung 4: Gantt-Chart mit Sprints, Releases, Terminen und Absenzen*

<div class="grid cards" markdown>

-   **MVP, Sprint 1**

    RDG liegt sauber auf GitHub, Board steht, Branch-Schutz aktiv, CI grün (Z1). Fertig am 12.11.2026.

-   **MLP, Sprint 2**

    Automatisches Deployment, Release nur nach Freigabe (Z2), erste KI-Pipeline mit Sicherheitsregeln (Z4). Fertig am 13.12.2026.

-   **MMP, Sprint 3**

    KI-Pipeline für vier Issue-Arten, 8 Test-Issues ausgewertet, Prompt-Injection-Test (Z3, Z4). Geplant bis 22.01.2027.

</div>

Ab dem **Feature-Freeze am 09.01.2027** bleibt die Zeit für Tests, Auswertung und Doku reserviert.

### 3.2 Product Backlog

Der Backlog liegt im [Kanban-Board](https://github.com/users/RuminahuiM/projects/1). Pro Ziel gibt es ein Epic mit den Stories als Unter-Issues: CI (Z1), DEP (Z2), AI (Z3), SEC (Z4), dazu PM für Projektmanagement und DOC für die Doku.

### 3.3 Kapazität und Sprint-Kalender

In Sprint 1 und 2 waren Samstag und Sonntag (je ca. 5 h) und Mittwoch (ca. 4 h) geplant, mit 20 Prozent Reserve pro Sprint, für Sprint 2 ca. 42 h. Nach der Retro von Sprint 2 arbeite ich in wenigen langen Blöcken: Sprint 3 hat sieben Blöcke von 4 bis 6 Stunden, zusammen mit den Terminen ca. 44 h. Beides liegt deutlich über den ca. 50 h, die die TBZ für die ganze Arbeit vorgibt. Die genauen Tage stehen im [Planning von Sprint 3](sprints/sprint-3/planning.md#3-umsetzungsplan).

![Arbeitskalender](assets/diagrams/kalender.svg)

*Abbildung 5: Geplante Arbeitstage und Tage mit Commits (Sprint 3 mit den langen Blöcken aus dem Planning)*

Der Kalender zeigt ehrlich, was passiert ist: Vom 15.11. bis 10.12. habe ich nicht am Projekt gearbeitet, länger als die Ferien (R-S01, Kapitel 5.3). Die offenen Stories von Sprint 2 habe ich vom 11. bis 14.12. umgesetzt.

### 3.4 SWOT-Analyse

<div class="rg-swot" markdown>

| | Hilfreich | Hinderlich |
| --- | --- | --- |
| **Intern** | **Stärken:** RDG funktioniert als MVP mit Tests und Pipelines; ich kenne Tool und Umfeld genau | **Schwächen:** kein Code-Review durch eine zweite Person; wenig Zeit neben Beruf und Schule |
| **Extern** | **Chancen:** KI-Agenten in CI/CD sind 2026 verfügbar und dokumentiert; Open Source macht RDG für andere nutzbar | **Risiken:** KI-Ergebnisse schwer vorhersehbar; Azure kostet Geld; Abhängigkeit von GitHub, Azure und Anthropic |

</div>

*Tabelle 3: SWOT-Analyse (Stand 07.11.2026)*

## 4. Durchführung

!!! abstract "Kurz gesagt"
    Sprint 1 war früher fertig als geplant. In Sprint 2 kam eine lange Pause, in der ich die Experten nicht informiert habe. Das Sprint-Ziel habe ich trotzdem erreicht, technisch lief der Sprint sehr gut.

### 4.1 Sprint 1: Sauberes DevOps-Projekt

<div class="rg-stats" markdown>

- **25 von 25** Story Points erledigt
- **4 Tage** früher fertig, am 12.11.2026
- **6 von 6** CI-Jobs grün, vorher 4 rot
- **MVP** als Release

</div>

Die Umsetzung startete erst am 07.11., weil ich zuerst das Einreichungsformular überarbeiten musste. Die Reparatur der CI war grösser als erwartet, mit KI-Unterstützung aber schneller erledigt als geschätzt. Wichtigste Erkenntnis aus der [Retrospektive](sprints/sprint-1/retro.md): Ich habe die Experten zu lange auf Antworten warten lassen. Seit Sprint 2 antworte ich innerhalb von zwei Tagen.

### 4.2 Sprint 2: Deployment, Release und erste KI-Pipeline

<div class="rg-stats" markdown>

- **59 von 60** Story Points erledigt
- **6** automatische Deployments am Stück
- **v0.1.0** erstes Release nach Freigabe
- **42 Min.** vom Issue bis in die Testumgebung durch den KI-Agenten

</div>

Das Sprint-Ziel ist erreicht ([Review](sprints/sprint-2/review.md), [Retro](sprints/sprint-2/retro.md)). Vom 15.11. bis 10.12. habe ich aber nicht am Projekt gearbeitet und die Experten in dieser Zeit nicht informiert. Die offenen Stories habe ich vom 11. bis 14.12. umgesetzt, den zweiten Teil der Installation als DEP-7 in Sprint 3 verschoben. Auf Wunsch der Experten kam DOC-6 dazu: diese Doku verständlicher und visueller machen. Offen bleibt PM-9, weil Besprechung 2 noch keinen Termin hat.

Wichtigste Erkenntnis aus der Retro: Technisch lief der Sprint sehr gut, das Projektmanagement nicht. Eine Pause allein ist kein Problem, eine Pause ohne Information an die Experten schon. In Sprint 3 plane ich wenige lange Arbeitsblöcke und informiere die Experten auch bei Verzug sofort.

### 4.3 Sprint 3: KI-Wartung als Versuch

!!! info "Folgt nach Sprint 3"

### 4.4 Fortschritt: Velocity und Burn-up

| Sprint | Geplante SP | Erledigte SP | Geschätzte Stunden (ohne KI) | Tatsächliche Stunden |
| --- | --- | --- | --- | --- |
| 1 | 25 | 25 | 27 | 16 |
| 2 | 60 (52 nach dem Auslagern von DEP-7, plus 8 für DOC-6 am 14.12.) | 59 | 75 | ca. 14 |
| 3 | folgt | | | |

*Tabelle 4: Velocity pro Sprint*

Die tatsächliche Zeit lag in Sprint 1 bei ca. 60 Prozent der Schätzung ohne KI, in Sprint 2 bei ca. 19 Prozent. Die Stunden von Sprint 2 sind nachträglich geschätzt, weil ich das Daily Journal erst am Schluss nachgetragen habe ([Review](sprints/sprint-2/review.md#6-velocity-und-zeit)).

![Story Points pro Sprint](assets/diagrams/velocity.svg)

*Abbildung 6: Story Points pro Sprint, geplant und erledigt (Stand 14.12.2026)*

![Burn-up](assets/diagrams/burnup.svg)

*Abbildung 7: Burn-up über Sprint 1 und 2: erledigte Story Points nach dem Datum, an dem die Stories geschlossen wurden. Die flache Strecke ist die Pause, offen bleibt PM-9*

### 4.5 Kommunikation mit den Experten

Nach jedem Sprint und vor jeder Besprechung poste ich den Stand im Teams-Kanal, mit Links in diese Doku. Während der Pause in Sprint 2 habe ich das versäumt, die Lücke ist in der Grafik sichtbar. Protokolle und Action Items stehen unter [Besprechungen](besprechungen/index.md).

![Abstimmungen mit den Experten](assets/diagrams/kommunikation.svg)

*Abbildung 8: Abstimmungen mit den Experten*

## 5. Risikomanagement

!!! abstract "Kurz gesagt"
    Jedes Risiko hat eine Massnahme und einen Plan B. Zwei Risiken sind eingetreten: Die CI brauchte mehr Arbeit als gedacht, und ich hatte weniger Zeit als geplant. Beide habe ich aufgefangen.

### 5.1 Methodik

Wahrscheinlichkeit mal Auswirkung, je 1 bis 3. Ab Score 4 beobachte ich ein Risiko aktiv, ab 6 hat es hohe Priorität. Alle Risiken stehen im [Risk Register](projekt/risk-register.md).

### 5.2 Risiko-Matrix und Massnahmen

![Risiko-Matrix](assets/diagrams/risiko-matrix.svg)

*Abbildung 9: Risiko-Matrix (Stand 14.12.2026)*

| ID | Risiko | Massnahme |
| --- | --- | --- |
| R-S01 | Sprints laufen über (Ferien, wenig Zeit) | 20 Prozent Reserve, Should- und Could-Stories zuerst streichen |
| R-T01 | Die KI macht falsche Änderungen | CI, Review jedes Pull Requests, Test vor dem Release |
| R-T02 | Prompt Injection oder zu viele Rechte für den Agenten | Nur meine Issues, minimale Rechte, kein Azure, eigener Test |
| R-K01 | Der KI-Teil ist schwieriger als gedacht | Z1 und Z2 zuerst, vier klar begrenzte Issue-Arten |
| R-S02 | Zu wenig Zeit für die Doku am Schluss | Feature-Freeze 09.01.2027, Doku in jedem Sprint |

*Tabelle 5: Risiken mit hoher Priorität und Massnahmen*

### 5.3 Eingetretene Risiken und Reaktion

| Risiko | Was passiert ist | Reaktion |
| --- | --- | --- |
| R-T03 Pipelines brauchen mehr Arbeit | Die CI war seit dem Import rot, 4 von 6 Jobs | Ein Pull Request pro Job, Diagnose direkt auf dem Runner. Alles grün am 11.11.2026 |
| R-S01 Zu wenig Zeit | Vom 15.11. bis 10.12. keine Arbeit am Projekt | Offene Stories am 11. bis 13.12. umgesetzt, DEP-7 nach Sprint 3 verschoben, Sprint 3 wird vor dem Feature-Freeze gekürzt |

*Tabelle 6: Eingetretene Risiken*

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

!!! abstract "Kurz gesagt"
    DevOps heisst: kleine Änderungen, oft und sicher ausliefern. RDG nutzt Continuous Delivery: Alles geht automatisch bis in die Testumgebung, das Release gebe ich frei. Ein KI-Agent darf mitarbeiten, aber nur mit wenigen Rechten.

### 7.1 RDG kurz erklärt

RDG pflegt Gruppen in Microsoft 365 nach Regeln in derselben Syntax wie bei Entra ID ([Abbildung 1](#11-ausgangslage-und-problemstellung)). Was RDG kann:

<div class="grid cards" markdown>

-   **Gruppen anlegen oder übernehmen**

    Bestehende Gruppen behalten ID und Mailadresse.

-   **Alle Gruppentypen**

    Sicherheitsgruppen, Microsoft-365-Gruppen, Verteilerlisten.

-   **Regeleditor mit Vorschau**

    Prüft die Regel beim Tippen und zeigt, wer in der Gruppe landen würde.

-   **Manuelle Ausnahmen**

    Einzelne Personen fix dazu oder fix ausgeschlossen.

-   **Schutz vor Fehlern**

    Ändert ein Lauf zu viele Mitglieder, wartet RDG auf eine Freigabe.

-   **Nachvollziehbar**

    Audit-Trail, Sync per Knopfdruck, Rollen Admin und Reader.

</div>

### 7.2 DevOps, CI/CD und Continuous Delivery

DevOps bringt Entwicklung und Betrieb zusammen: Änderungen sollen klein, häufig und sicher in Betrieb gehen. Die drei Begriffe unterscheiden sich darin, wie weit die Automatik geht:

![Continuous Integration, Delivery und Deployment](assets/diagrams/cicd-begriffe.svg)

*Abbildung 10: Continuous Integration, Continuous Delivery und Continuous Deployment im Vergleich*

RDG nutzt **Continuous Delivery**: Jeder Merge auf `main` landet automatisch in der Testumgebung (Z2), ein Release gibt es aber erst nach meiner Freigabe. Wie gut eine Auslieferung funktioniert, misst die DORA-Forschung mit Kennzahlen wie Deployment Frequency und Change Lead Time.[^dora] Für diese Arbeit ist die Change Lead Time interessant: Wie schnell kommt eine Änderung, auch vom KI-Agenten, in der Testumgebung an?

### 7.3 GitHub Flow, Conventional Commits und SemVer

![GitHub Flow](assets/diagrams/github-flow.svg)

*Abbildung 11: GitHub Flow mit Conventional Commits und SemVer am Beispiel der ersten Änderung des KI-Agenten*

- **GitHub Flow:** Jede Änderung bekommt einen kurzen Branch von `main`, dann folgen Pull Request, Prüfung und Merge.[^flow] `main` ist immer lauffähig. Für ein kleines Projekt ist das einfacher als Git Flow ([ADR 0003](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0003-branching-github-flow.md)).
- **Conventional Commits:** Commit-Nachrichten haben eine feste Form wie `feat: ...` oder `fix: ...`.[^cc] So sieht man in der Historie, was sich geändert hat.
- **Semantic Versioning:** Versionen heissen `MAJOR.MINOR.PATCH`.[^semver] `fix` erhöht PATCH, `feat` MINOR, eine inkompatible Änderung MAJOR.

### 7.4 Infrastructure as Code mit OpenTofu

Die Azure-Ressourcen von RDG sind als Code beschrieben, nicht von Hand im Portal angelegt. RDG nutzt OpenTofu, die Open-Source-Variante von Terraform. Ein `plan` zeigt vor jeder Änderung, was passieren würde, ein `apply` setzt es um. Die CI testet die Konfiguration ohne echte Azure-Ressourcen.

### 7.5 KI-Agenten in der Softwarewartung

Ein KI-Agent ist ein Sprachmodell, das Werkzeuge benutzt: Dateien lesen, Code ändern, Tests ausführen, einen Pull Request erstellen. In GitHub Actions startet ihn ein Ereignis, etwa ein Label auf einem Issue.[^agent] Seine Ergebnisse sind nicht vorhersehbar. Darum bleibt ein Mensch an zwei Stellen in der Schleife (Human in the Loop): beim Review und bei der Freigabe des Releases.

Der Agent kann sich mit einem API-Key (Abrechnung pro Token) oder mit einem Token aus einem Claude-Abo anmelden.[^gha] Ich nutze das Abo ([ADR 0004](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0004-ai-agent-authentication.md)): keine Zusatzkosten, dafür teilt sich der Agent die Limits mit meiner normalen Nutzung.

### 7.6 Sicherheit: Least Privilege, OIDC und Prompt Injection

- **Least Privilege:** Jede Komponente bekommt nur die Rechte, die sie braucht. Der Agent darf einen Pull Request erstellen, aber nicht auf `main` pushen und nicht auf Azure zugreifen.
- **OIDC statt Secrets:** Die Pipeline holt sich für jeden Lauf ein kurzlebiges Token, statt ein Passwort zu speichern.[^oidc] Eine Vertrauensregel in Azure legt fest, wer eines bekommt (Kapitel 10.3).
- **Prompt Injection:** Ein Angreifer versteckt Anweisungen in einem Text, den das Modell liest, zum Beispiel in einem Issue. Die OWASP Top 10 für LLM-Anwendungen führen das als grösstes Risiko, zusammen mit zu vielen Rechten ("Excessive Agency").[^owasp] Die Gegenmassnahmen sind die Grenzen aus Z4, getestet in T-07.

Eine optionale Idee (SEC-5): Ein KI-Chat ohne gefährliche Rechte nimmt Anliegen entgegen und schreibt daraus ein sauberes Issue nach Vorlage. Das ähnelt dem "Dual LLM"-Muster.[^dual] Verhindern lässt sich Prompt Injection so nicht ganz, aber der mögliche Schaden wird kleiner.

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

!!! abstract "Kurz gesagt"
    Die Anforderungen leiten sich aus Z1 bis Z4 ab. Jede hat einen Nachweis. Die Anforderungen an RDG selbst stehen im RDG-Repository.

| ID | Anforderung | Ziel | Nachweis |
| --- | --- | --- | --- |
| FR-01 | Merge auf `main` nur per Pull Request und nur mit grüner CI | Z1 | T-01, T-02 |
| FR-02 | Die CI prüft Linting, Tests, API-Verträge, Infrastruktur und Sicherheit | Z1 | CI-Läufe |
| FR-03 | Jeder Merge auf `main` deployt automatisch in die Testumgebung | Z2 | T-03, T-05 |
| FR-04 | Ein Smoke-Test entscheidet nach jedem Deployment über Erfolg | Z2 | T-03 |
| FR-05 | Ein Release entsteht nur nach meiner Freigabe | Z2 | T-04 |
| FR-06 | Mein Label `auto-maintain` auf meinem Issue startet den KI-Agenten | Z3 | AI-1 |
| FR-07 | Der Agent erstellt Branch, Änderung, Tests und Pull Request | Z3 | KI-Auswertung |
| FR-08 | Dauer und Kosten pro Durchlauf sind nachvollziehbar | Z3 | KI-Auswertung |
| NFR-01 | Keine langlebigen Azure-Credentials in der Pipeline (OIDC) | Z2, Z4 | ADR 0001 |
| NFR-02 | Der Agent hat minimale Rechte: kein Push auf `main`, kein Azure | Z4 | T-07, T-08 |
| NFR-03 | Der Agent reagiert nur auf meine Issues | Z4 | T-06 |
| NFR-04 | Limits für Laufzeit und Runden pro Durchlauf | Z3, Z4 | Konfiguration |
| NFR-05 | Jeder Schritt ist nachvollziehbar (Logs, Pull Requests, Board) | alle | Logs, Board |
| NFR-06 | Keine Secrets und keine echten Personendaten in den Repositories | Compliance | Security-Job, Review |
| NFR-07 | Der Agent läuft über das bestehende Claude-Abo | Z3 | AI-9 |

*Tabelle 7: Funktionale (FR) und nicht-funktionale (NFR) Anforderungen*

## 9. Architektur und Design

!!! abstract "Kurz gesagt"
    RDG läuft in Azure im Tenant der Firma. Rund um RDG habe ich eine Pipeline auf GitHub gebaut: Jede Änderung, auch vom KI-Agenten, geht über einen Pull Request, wird automatisch geprüft und getestet, und an zwei Stellen entscheide ich.

### 9.1 Architektur von RDG

![Architektur von RDG](assets/diagrams/architektur.svg)

*Abbildung 12: Architektur von RDG in Azure*

<div class="rg-explain" markdown>

- **IT-Admin:** Pflegt die Regeln in der Web-App, zum Beispiel "alle aus der Abteilung Verkauf", und muss keine Mitglieder mehr von Hand nachtragen.
- **Web-App** (Azure Static Web Apps, React): Hier entstehen die Regeln. Vor dem Speichern zeigt eine Vorschau, wer in der Gruppe landen würde.
- **API** (Azure Functions): Nimmt die Anfragen der Web-App an, rechnet die Vorschau mit der Engine und speichert Regeln in der Datenbank.
- **Sync** (Azure Automation): Läuft alle 15 Minuten und gleicht alle Gruppen mit den aktuellen Benutzerdaten ab.
- **Engine** (PowerShell-Modul): Das Herz von RDG. API und Sync nutzen dieselbe Engine, darum stimmt die Vorschau immer mit dem echten Ergebnis überein.
- **Datenbank** (Cosmos DB): Speichert Regeln und einen Verlauf, wer wann in eine Gruppe kam oder sie verlassen hat.
- **Key Vault und Monitor:** Schlüssel liegen im Key Vault, Azure Monitor meldet Fehler als Alarm.
- **Microsoft 365:** Hier leben die echten Gruppen. RDG liest die Benutzer aus Entra ID und schreibt Mitglieder in Gruppen und Verteilerlisten, auch in Exchange Online.

</div>

### 9.2 Gesamtbild: GitHub, Azure und KI-Agent

So spielen GitHub, die Testumgebung in Azure und der KI-Agent zusammen:

![Gesamtbild](assets/diagrams/gesamtbild.svg)

*Abbildung 13: Gesamtbild der Pipeline mit GitHub, Anthropic und Azure*

<div class="rg-explain" markdown>

- **Ich (Maintainer):** Schreibe Issues, setze das Label für den Agenten, prüfe Pull Requests und gebe Releases frei.
- **Repository rdg:** Code, Tests, Infrastruktur und Doku von RDG. `main` ist durch ein Ruleset geschützt: Änderungen nur per Pull Request mit grüner CI, ohne Ausnahme.
- **Renovate:** Schlägt Updates von Abhängigkeiten als Pull Request vor. Sie laufen durch dieselbe CI wie alles andere.
- **CI:** Sechs Prüfungen auf jedem Pull Request (Kapitel 11.1). Ist eine rot, ist der Merge gesperrt.
- **auto-maintain:** Startet den KI-Agenten, wenn ich das Label auf eines meiner Issues setze. Der Agent arbeitet auf einem eigenen Branch und liefert einen Pull Request.
- **deploy-test und release:** Deployen nach jedem Merge in die Testumgebung, bei einem Tag zusätzlich mit Freigabe und Release (Kapitel 10.3).
- **GitHub Pages:** Veröffentlicht die Doku von RDG und diese Doku als Website.
- **Claude:** Das Sprachmodell hinter dem Agenten. Es läuft über mein Claude-Abo, das Token liegt nur als Secret im Repository.
- **Entra ID:** Prüft beim Deployment das OIDC-Token der Pipeline. Nur `main` und Release-Tags in der Umgebung `test` bekommen Zugriff.
- **RDG Testumgebung:** Eine vollständige Installation von RDG im Tenant Rumi Designs mit 15 erfundenen Testbenutzern.
- **State:** Der Zustand von OpenTofu, verschlüsselt in einem Storage Account. Nur die Pipeline und mein Notzugang dürfen ihn ändern.

</div>

### 9.3 Der Weg einer Änderung

Das ist der Kern der Arbeit: Jede Änderung nimmt denselben Weg, egal ob sie von mir oder vom KI-Agenten kommt. Weisse Stationen laufen automatisch, an den violetten entscheide ich.

![Der Weg einer Änderung](assets/diagrams/weg-einer-aenderung.svg)

*Abbildung 14: Der Weg einer Änderung vom Issue bis zum Release*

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

### 9.4 Schnittstellen und Einflussgrössen

| Schnittstelle | Wofür | Einfluss auf das Projekt |
| --- | --- | --- |
| GitHub | Code, Pipelines, Board, Doku | Zentrale Plattform, Limits des Free-Plans |
| Microsoft Azure | Testumgebung von RDG | Kosten ca. 27 USD pro Monat, Login per OIDC |
| Microsoft 365 (Tenant Rumi Designs) | Benutzer, Gruppen, Exchange für Tests | Eigener Tenant, nur Testbenutzer |
| Anthropic (Claude-Abo) | KI-Agent | Limits teilt der Agent mit meiner Nutzung, Qualität offen |
| Experten, Teams | Feedback, Freigaben | Besprechungen bestimmen die Sprint-Enden |

*Tabelle 8: Schnittstellen und Einflussgrössen*

### 9.5 Evaluation der Lösungsansätze

Wichtige Entscheidungen halte ich im RDG-Repository als Architecture Decision Record (ADR) fest, mit Varianten und Begründung.

<div class="rg-decide" markdown>

| Entscheidung | Varianten | Entscheid | Warum |
| --- | --- | --- | --- |
| Plattform für das Deployment | GitHub Actions, Azure DevOps, von Hand | GitHub Actions | Code, Board und Pipelines an einem Ort ([ADR 0001](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0001-deploy-test-environment-with-github-actions.md)) |
| Branching | GitHub Flow, Git Flow, Trunk-based | GitHub Flow | Jede Änderung, auch vom Agenten, geht über einen Pull Request ([ADR 0003](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0003-branching-github-flow.md)) |
| Lizenz | MIT, Apache-2.0, GPL-3.0 | MIT | Einfach, verträgt sich mit allen Bibliotheken ([ADR 0002](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0002-license-mit.md)) |
| Tenant für Tests | Reiner Test-Tenant, eigener Geschäftstenant, Entwicklertenant | Geschäftstenant Rumi Designs | Keine zweite Lizenz, realistische Bedingungen, nur Testbenutzer |
| Login nach Azure | OIDC, Client-Secret | OIDC | Kein Passwort, das gestohlen werden kann ([ADR 0001](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0001-deploy-test-environment-with-github-actions.md)) |
| KI-Agent | Claude Code, andere Agenten | Claude Code | Offizielle GitHub Action, Regeln per `CLAUDE.md` |
| Anmeldung des Agenten | Claude-Abo, API-Key, Microsoft Foundry, eigenes Modell | Claude-Abo | Keine Zusatzkosten, API-Key mit Limit als Plan B ([ADR 0004](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0004-ai-agent-authentication.md)) |

</div>

*Tabelle 9: Entscheidungen und Varianten*

### 9.6 Compliance und rechtliche Aspekte

| Thema | Umgang |
| --- | --- |
| Lizenz | RDG ist Open Source unter MIT ([ADR 0002](https://github.com/RuminahuiM/rdg/blob/main/docs/adr/0002-license-mit.md)). Rechteinhaber bin ich, RDG ist in meiner Freizeit entstanden |
| Datenschutz | Keine echten Personendaten in Repositories und Testumgebung, Testbenutzer sind erfunden |
| Secrets | Login per OIDC ohne Passwort. Einziges Secret ist das Token des Agenten. Secret Scanning mit Push Protection ist aktiv |
| Produktive Umgebung | Die Installation beim ersten Anwender bleibt unverändert |
| KI-generierter Inhalt | Wird geprüft wie jeder andere Beitrag und ist [deklariert](#141-deklaration-der-ki-nutzung) |

*Tabelle 10: Compliance*

## 10. Umsetzung

!!! abstract "Kurz gesagt"
    Sprint 1 hat das Repository sauber gemacht und die CI repariert. Sprint 2 hat das automatische Deployment, das Release mit Freigabe und den KI-Agenten mit seinen Grenzen gebaut. Der erste Lauf des Agenten war nach 42 Minuten in der Testumgebung.

Hier steht, was ich gebaut habe und warum. Tabellen, Konfiguration und Fehlersuche stehen in [Umsetzung im Detail](nachweise/umsetzung-details.md).

### 10.1 Repository und Arbeitsregeln (Z1)

Das RDG-Repository ist öffentlich und steht unter der MIT-Lizenz. Ich habe mich für GitHub Flow entschieden, weil so jede Änderung, ob von mir oder vom KI-Agenten, denselben Weg über einen Pull Request nimmt. Der Pull Request ist damit auch die Kontrollstelle für den Agenten.

Die Regeln stehen in der `CONTRIBUTING.md`: Branch pro Änderung, Conventional Commits, Merge per Squash, Versionen nach SemVer. Technisch schützt ein Ruleset `main`: nur per Pull Request, alle 6 CI-Jobs müssen grün sein, und es gibt keine Ausnahme, auch nicht für mich ([Details](nachweise/umsetzung-details.md#repository-und-arbeitsregeln)).

### 10.2 CI-Pipeline (Z1)

<div class="rg-stats" markdown>

- **6 Jobs** parallel, je ein Pull Request zur Reparatur
- **612 Tests** grün, 21 davon neu
- **93 %** Testabdeckung der Engine
- **1,5 Min.** pro Durchlauf

</div>

Die CI kam aus dem MVP mit, lief auf GitHub aber nie grün: 4 von 6 Jobs schlugen fehl. Ich habe pro Job einen eigenen Pull Request gemacht, damit jede Ursache nachvollziehbar bleibt. Dabei kam auch ein echter Fehler im Produkt ans Licht: Die API nannte bei ungültigen Anfragen das falsche Feld. Danach habe ich jede Reparatur noch einmal geprüft, ob sie das Problem löst oder nur die CI grün macht, und zwei Stellen verbessert ([Ursachen im Detail](nachweise/umsetzung-details.md#ci-pipeline)).

### 10.3 Deployment und Release (Z2)

**Testumgebung:** RDG läuft zum Testen vollständig im Tenant meiner Firma Rumi Designs, mit 15 erfundenen Testbenutzern, einem Budget-Alarm und Kosten von ca. 27 USD pro Monat. Der Nachteil: Die Pipeline deployt automatisch in einen echten Tenant. Weil dort nur Testbenutzer sind, ist das Risiko klein (R-E03). Beim Einrichten fielen ein paar Hürden an, etwa eine Azure-Region, die keine neuen Kunden mehr annimmt ([Details](nachweise/umsetzung-details.md#testumgebung-und-installation)).

**Anmeldung ohne Passwort:** Die Pipeline meldet sich per OIDC bei Azure an. Sie speichert kein Passwort, sondern holt für jeden Lauf ein Token, das nur Minuten gilt.

![Anmeldung per OIDC](assets/diagrams/oidc.svg)

*Abbildung 15: Anmeldung der Pipeline per OIDC, ohne gespeichertes Passwort*

**Deployment und Release:** Nach jedem Merge baut die Pipeline das Paket einmal und deployt es in die Testumgebung. Für ein Release läuft dasselbe Paket noch einmal durch und wartet dann auf meine Freigabe. So wird genau das veröffentlicht, was getestet ist ("einmal bauen, mehrfach verwenden").

![Deployment und Release](assets/diagrams/deployment.svg)

*Abbildung 16: Deployment nach einem Merge und Release nach einem Tag*

Ein Schutz verhindert Schäden: Will der Plan von OpenTofu etwas ersetzen oder löschen, stoppt der Lauf vor dem Apply. Weiter geht es nur, wenn ich den Plan gelesen habe und den Lauf bewusst neu starte (T-09).

Bis zum ersten grünen Deployment brauchte es fünf Anläufe. Drei Fehler zeigten sich erst in der echten Umgebung und sind behoben ([Details](nachweise/umsetzung-details.md#erste-deployments)). Seither liefen 6 Deployments am Stück automatisch durch (T-05), und am 13.12. erschien das erste Release [`v0.1.0`](https://github.com/RuminahuiM/rdg/releases/tag/v0.1.0) nach meiner Freigabe (T-04).

### 10.4 KI-Pipeline (Z3)

Der Agent ist Claude Code, gestartet über die offizielle GitHub Action. Setze ich das Label `auto-maintain` auf eines meiner Issues, arbeitet er auf einem eigenen Branch, führt die Prüfungen aus und erstellt einen Pull Request. Seine Regeln stehen in `CLAUDE.md` im RDG-Repository: wie er arbeitet, was er nicht anfassen darf und wann er fertig ist.

Der erste Lauf am 13.12. war ein einfaches, echtes Issue: Die Settings-Seite soll die installierte Version zeigen ([RDG-Issue #34](https://github.com/RuminahuiM/rdg/issues/34)).

![Erster Lauf des KI-Agenten](assets/diagrams/erster-lauf.svg)

*Abbildung 17: Erster Lauf des KI-Agenten: 42 Minuten vom Label bis in die Testumgebung, der grösste Teil ist mein Review*

Der Agent brauchte 3 Minuten für einen sauberen Pull Request mit Tests ([RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36)). Der Engpass bin ich: Das Review dauerte fast zehnmal so lang. Die Auswertung mit 8 Test-Issues folgt in Sprint 3 ([KI-Auswertung](nachweise/ki-auswertung.md)).

### 10.5 Sicherheitsrahmen für den Agenten (Z4)

Zwischen einem Issue und einer Änderung auf `main` liegen fünf Schleusen. Jede stoppt etwas anderes, und für die meisten gibt es einen Test.

![Fünf Schleusen](assets/diagrams/schleusen.svg)

*Abbildung 18: Fünf Schleusen zwischen einem Issue und einer Änderung auf `main`*

Was bleibt: Der Agent führt Tests aus, also Code, den er selbst ändern kann. Ein bösartiges Issue könnte ihn so dazu bringen, im Runner etwas anderes zu tun. Darum startet nur ein Issue von mir den Agenten, und der Runner hat keinen Zugang zu Azure. Ob das gegen Prompt Injection hält, prüft T-07 in Sprint 3. Die genauen Rechte und Werkzeuge stehen in [Umsetzung im Detail](nachweise/umsetzung-details.md#grenzen-des-ki-agenten).

## 11. Test und Qualitätssicherung

!!! abstract "Kurz gesagt"
    Die CI prüft jede Änderung auf sieben Ebenen. Dazu kommen ein Smoke-Test nach jedem Deployment und Tests der Pipeline selbst, zum Beispiel ob ein fehlerhafter Pull Request blockiert wird.

### 11.1 Teststrategie

| Ebene | Was geprüft wird | Werkzeug | CI-Job |
| --- | --- | --- | --- |
| Statische Analyse | Regeln, Formatierung, Typen | PSScriptAnalyzer, ESLint, TypeScript | powershell lint, web |
| Unit-Tests | Engine, API, Runbooks, Web-App | Pester, Vitest | engine, web |
| Regel-Konformität | Regeln werten gleich aus wie bei Entra ID | eigene Suite | engine |
| Verträge | JSON-Schemas, OpenAPI | Redocly, Schema-Checks | contracts |
| End-to-End | Web-App gegen gemockte API | Playwright | web |
| Infrastruktur | Format, Lint, Plan mit gemocktem Provider | OpenTofu, TFLint | infra |
| Sicherheit | Unsichere Einstellungen, verwundbare Pakete | Trivy, npm audit | security |

*Tabelle 11: Testebenen der CI*

Neu in dieser Arbeit: der **Smoke-Test** nach jedem Deployment, **Tests der Pipeline** selbst (T-01 bis T-10 im [Testprotokoll](nachweise/testprotokoll.md)) und **manuelle Tests** in der Testumgebung vor jedem Release.

### 11.2 Testprotokoll

Testfälle und Ergebnisse stehen im [Testprotokoll](nachweise/testprotokoll.md).

### 11.3 Nachweise pro Ziel

Die Ziele und ihre Nachweise stehen in [Kapitel 12.1](#121-zielerreichung). Drei Belege für Z1:

![CI-Lauf von RDG-PR #17 mit rotem Job engine](assets/nachweise/t-01-ci-rot.png)

*Abbildung 19: Fehlerhafter Pull Request: Job `engine` rot, Merge blockiert (T-01, [RDG-PR #17](https://github.com/RuminahuiM/rdg/pull/17))*

![Ruleset main in den Einstellungen des RDG-Repositorys, Bypass-Liste leer](assets/nachweise/ruleset-main.png)

*Abbildung 20: Ruleset für `main` ohne Ausnahmen: Es gilt für alle, auch für mich und den KI-Agenten*

![CI-Lauf nach dem Merge von RDG-PR #36, alle Jobs grün](assets/nachweise/ci-gruen-main.png)

*Abbildung 21: Grüne CI nach einem Merge auf `main`*

## 12. Ergebnis und Abnahme

### 12.1 Zielerreichung

<div class="rg-chips" markdown>

| Ziel | Status | Nachweis | Bemerkung |
| --- | --- | --- | --- |
| Z1 | erreicht (12.11.2026) | T-01, T-02, Abbildungen 19 bis 21 | Sprint 1; T-02 am 14.12.2026 nachgeholt |
| Z2 | erreicht (13.12.2026) | T-03, T-04, T-05, T-09, T-10 | 6 automatische Deployments, Release `v0.1.0` nach Freigabe |
| Z3 | in Arbeit | AI-1, [KI-Auswertung](nachweise/ki-auswertung.md) | Erster Lauf erfolgreich, 8 Test-Issues in Sprint 3 |
| Z4 | in Arbeit | T-02, T-06, T-08 | Prompt-Injection-Test (T-07) in Sprint 3 |

</div>

*Tabelle 12: Zielerreichung*

### 12.2 Auswertung der KI-Wartung

!!! info "Folgt in Sprint 3"
    Zusammenfassung der [KI-Auswertung](nachweise/ki-auswertung.md): was die KI kann, wo sie scheitert, wie viel Aufwand für mich bleibt.

### 12.3 Installation und Inbetriebnahme

Die Installation von RDG beschreibt der [Install Guide](https://github.com/RuminahuiM/rdg/blob/main/docs/guides/20-install-guide.md) im RDG-Repository.

!!! info "Folgt in Sprint 3 (DEP-7)"
    Wie die Testumgebung und die Pipelines (Deployment, Release, KI-Agent) eingerichtet werden.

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
    Für Recherche, Texte, Grafiken und Code habe ich Claude (Anthropic) als Assistenten eingesetzt. Alle Ergebnisse habe ich geprüft und verantworte sie selbst. Übernommene fremde Texte und Code-Teile sind im Text mit Quelle gekennzeichnet.

### 14.2 Repository-Navigation und Setup

| Was | Wo |
| --- | --- |
| Produkt-Code von RDG | [github.com/RuminahuiM/rdg](https://github.com/RuminahuiM/rdg) |
| Doku von RDG (Design, Guides, ADRs) | [ruminahuim.github.io/rdg](https://ruminahuim.github.io/rdg/) |
| Installationsanleitung RDG | [Install Guide](https://github.com/RuminahuiM/rdg/blob/main/docs/guides/20-install-guide.md) |
| Diese Dokumentation | [github.com/RuminahuiM/rdg-semesterarbeit](https://github.com/RuminahuiM/rdg-semesterarbeit), lokal mit `pip install -r requirements.txt` und `mkdocs serve` |
| Grafiken dieser Doku | `scripts/diagrams/build.py` erzeugt sie neu, siehe README |
| Kanban-Board | [GitHub Projects](https://github.com/users/RuminahuiM/projects/1) |

*Tabelle 13: Repository-Navigation*

### 14.3 Quellenverzeichnis

Siehe [Quellen](anhang/quellen.md).

### 14.4 Glossar

Siehe [Glossar](anhang/glossar.md). Fachbegriffe zeigen auf der Website ihre Erklärung, wenn man mit der Maus darüberfährt.

### 14.5 Abbildungsverzeichnis

| Nr. | Abbildung | Kapitel |
| --- | --- | --- |
| 1 | RDG im Prinzip | [1.1](#11-ausgangslage-und-problemstellung) |
| 2 | Stakeholder und ihre Interessen | [1.3](#13-stakeholder) |
| 3 | Scrum-Zyklus in der Solo-Anwendung | [2.2](#22-scrum-in-der-solo-anwendung) |
| 4 | Gantt-Chart mit Sprints, Releases, Terminen und Absenzen | [3.1](#31-roadmap-und-gantt-chart) |
| 5 | Geplante Arbeitstage und Tage mit Commits | [3.3](#33-kapazitat-und-sprint-kalender) |
| 6 | Story Points pro Sprint | [4.4](#44-fortschritt-velocity-und-burn-up) |
| 7 | Burn-up über Sprint 1 und 2 | [4.4](#44-fortschritt-velocity-und-burn-up) |
| 8 | Abstimmungen mit den Experten | [4.5](#45-kommunikation-mit-den-experten) |
| 9 | Risiko-Matrix | [5.2](#52-risiko-matrix-und-massnahmen) |
| 10 | Continuous Integration, Delivery und Deployment | [7.2](#72-devops-cicd-und-continuous-delivery) |
| 11 | GitHub Flow mit Conventional Commits und SemVer | [7.3](#73-github-flow-conventional-commits-und-semver) |
| 12 | Architektur von RDG in Azure | [9.1](#91-architektur-von-rdg) |
| 13 | Gesamtbild der Pipeline | [9.2](#92-gesamtbild-github-azure-und-ki-agent) |
| 14 | Der Weg einer Änderung | [9.3](#93-der-weg-einer-anderung) |
| 15 | Anmeldung der Pipeline per OIDC | [10.3](#103-deployment-und-release-z2) |
| 16 | Deployment und Release | [10.3](#103-deployment-und-release-z2) |
| 17 | Erster Lauf des KI-Agenten | [10.4](#104-ki-pipeline-z3) |
| 18 | Fünf Schleusen zwischen Issue und `main` | [10.5](#105-sicherheitsrahmen-fur-den-agenten-z4) |
| 19 | Fehlerhafter Pull Request blockiert (T-01) | [11.3](#113-nachweise-pro-ziel) |
| 20 | Ruleset für `main` ohne Ausnahmen | [11.3](#113-nachweise-pro-ziel) |
| 21 | Grüne CI nach einem Merge auf `main` | [11.3](#113-nachweise-pro-ziel) |

Die Grafiken 1 bis 18 habe ich mit einem eigenen Skript gezeichnet (`scripts/diagrams/`). Die Produkt-Icons stammen aus den Azure Architecture Icons von Microsoft, aus Simple Icons und aus Material Design Icons (siehe [Quellen](anhang/quellen.md)).

### 14.6 Tabellenverzeichnis

| Nr. | Tabelle | Kapitel |
| --- | --- | --- |
| 1 | Ziele | [1.4](#14-ziele-smart) |
| 2 | Scope | [1.5](#15-scope-und-abgrenzung) |
| 3 | SWOT-Analyse | [3.4](#34-swot-analyse) |
| 4 | Velocity pro Sprint | [4.4](#44-fortschritt-velocity-und-burn-up) |
| 5 | Risiken mit hoher Priorität und Massnahmen | [5.2](#52-risiko-matrix-und-massnahmen) |
| 6 | Eingetretene Risiken | [5.3](#53-eingetretene-risiken-und-reaktion) |
| 7 | Anforderungen | [8](#8-anforderungen) |
| 8 | Schnittstellen und Einflussgrössen | [9.4](#94-schnittstellen-und-einflussgrossen) |
| 9 | Entscheidungen und Varianten | [9.5](#95-evaluation-der-losungsansatze) |
| 10 | Compliance | [9.6](#96-compliance-und-rechtliche-aspekte) |
| 11 | Testebenen der CI | [11.1](#111-teststrategie) |
| 12 | Zielerreichung | [12.1](#121-zielerreichung) |
| 13 | Repository-Navigation | [14.2](#142-repository-navigation-und-setup) |
| A1 bis A9 | Tabellen in [Umsetzung im Detail](nachweise/umsetzung-details.md) | Nachweise |
