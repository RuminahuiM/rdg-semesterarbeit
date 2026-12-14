# Traceability

Verbindet die Ziele mit Stories, Sprints, Nachweisen und den Bewertungskriterien der TBZ. Wird in jedem Sprint Review nachgeführt.

## Ziele zu Sprints und Nachweisen

| Ziel | Sprint | Stories | Nachweis | Status |
| --- | --- | --- | --- | --- |
| Z1 Sauberes DevOps-Projekt | 1 (CI-6 in 2) | CI-1 bis CI-6 | Fehlerhafter Pull Request wird blockiert ([T-01](../nachweise/testprotokoll.md), bestanden 11.11.2026) | erreicht (T-01, T-02) |
| Z2 Automatisches Deployment und Freigabe | 2 | DEP-1 bis DEP-7, ADR 0001 | 5 automatische Deployments, 1 freigegebenes Release | erreicht (T-03, T-04, T-05, T-09, T-10); DEP-7 in Sprint 3 |
| Z3 KI-Wartung als Versuch | 2, 3 | AI-1 bis AI-10 (AI-8 wont) | Auswertung der 8 Test-Issues | läuft: Durchstich AI-1 erfolgreich, Auswertung in Sprint 3 |
| Z4 Die KI bleibt eingeschränkt | 2, 3 | SEC-1 bis SEC-5 | Prompt-Injection-Test ohne unerlaubte Aktion | läuft: T-02, T-06, T-08 bestanden, T-07 in Sprint 3 |

```mermaid
flowchart LR
    Z1["Z1 Sauberes<br/>DevOps-Projekt"] --> C["CI-1 bis CI-6"] --> T1["T-01, T-02"]
    Z2["Z2 Deployment<br/>und Freigabe"] --> D["DEP-1 bis DEP-6<br/>(DEP-7 in Sprint 3)"] --> T2["T-03, T-04, T-05,<br/>T-09, T-10"]
    Z3["Z3 KI-Wartung"] --> A1["AI-1, AI-9"] --> V["Durchstich"]
    Z3 --> A2["AI-2 bis AI-5"] --> K["KI-Auswertung<br/>der 8 Test-Issues"]
    Z4["Z4 KI eingeschränkt"] --> S1["SEC-1 bis SEC-3"] --> T4["T-02, T-06, T-08"]
    Z4 --> S4["SEC-4"] --> T7["T-07 Prompt Injection"]
    classDef ok fill:#2f7a46,stroke:#2f7a46,color:#ffffff
    classDef open fill:transparent,stroke-dasharray:5 4
    class T1,T2,V,T4,C,D,A1,S1 ok
    class A2,K,S4,T7 open
```

Grün: erledigt und nachgewiesen. Gestrichelt: folgt in Sprint 3.

## Bewertungskriterien zu Deliverables

Kriterien laut Kompetenzmatrix im Merkblatt A, 4. Semester.

| Kriterium | Wichtigste Deliverables |
| --- | --- |
| 1. Substanz, Aufbau des Inhalts | Diese Doku, Projektdokumentation |
| 2. Darstellung der Theorie | Scrum-Setup, Roadmap, Risiko-Matrix, Theorie-Kapitel in der Projektdokumentation |
| 3. Verknüpfung Theorie und Praxis (Projektmanagement) | Sprint Plannings, Reviews, Retros, Daily Journal, Besprechungsprotokolle, Board |
| 4. Verknüpfung Theorie und Praxis (fachlich) | Pipelines, Branch-Schutz, Deployments, KI-Pipeline, ADRs und Design im RDG-Repository |
| 5. Reflexionstiefe | Retros, Auswertung der KI-Issues, Risk-Register-Historie, Reflexions-Kapitel |
| 6. Kolloquium | Schlusspräsentation mit Live-Demo |

## Pflichtinhalte laut Merkblatt zu Kapiteln

| Pflichtinhalt (Merkblatt A, 4. Semester) | Wo |
| --- | --- |
| Projektablauf | [Projektdokumentation](../projektdokumentation.md) Kapitel 2 bis 4, [Sprints](../sprints/index.md) |
| Evaluation von Lösungen | Kapitel 9.4, ADRs im RDG-Repository |
| Theoretische Lösungsansätze mit Begründung (System-Design) | Kapitel 7 und 9 |
| Dokumentation der Installation und Inbetriebnahme | Kapitel 12.3, Install Guide im RDG-Repository |
| Anpassung von Software oder Konfiguration | Kapitel 10 |
| Projektdokumentation | diese Doku |
| Projektabnahme, Übergabe, Schulung | Kapitel 12, [Schlusspräsentation](../abschluss/praesentation.md) |
| Beziehungen, Einflussgrössen und Schnittstellen | Kapitel 1.3 (Stakeholder) und 9.3 |
| Risikoanalyse und -management | Kapitel 5, [Risk Register](risk-register.md) |
| Compliance und rechtliche Aspekte | Kapitel 9.5, Deklaration der KI-Nutzung in Kapitel 14.1 |
| Optional: messbare Projektevaluation | Kapitel 12.2, [KI-Auswertung](../nachweise/ki-auswertung.md) |

## Empfehlungen der TBZ zu Darstellung und Ablauf

| Empfehlung | Wo |
| --- | --- |
| Bericht in einer Datei, Abbildungs- und Tabellenverzeichnis, beschriftete Tabellen und Bilder | [Projektdokumentation](../projektdokumentation.md), Kapitel 14 |
| Zusammenfassung | Projektdokumentation, Abschnitt Zusammenfassung |
| SMART-Ziele, Project Summary, Arbeitsweise begründet | Kapitel 1 und 2 |
| User Stories mit Akzeptanzkriterien als Checkliste, Definition of Done | [Board](https://github.com/users/RuminahuiM/projects/1), [Scrum-Setup](scrum-setup.md) |
| Roadmap mit MVP, MLP, MMP und Gantt-Chart | [Roadmap](roadmap.md), Kapitel 3 |
| MoSCoW und Story Points | Board, Kapitel 2.4 |
| Sprint Planning, Review und Retro dokumentiert, Experten informiert | [Sprints](../sprints/index.md), Kapitel 4.5 |
| Besprechungsprotokolle mit Action Items | [Besprechungen](../besprechungen/index.md) |
| SWOT-Analyse | Kapitel 3.5 |
| Architekturdiagramm | Kapitel 9.1 und 9.2 |
| Risiko-Matrix mit Massnahmen | [Risk Register](risk-register.md) |
| Fortschritt sichtbar (Velocity, Burn-up) | Kapitel 4.4, Sprint Reviews |
| Testfälle und Testprotokoll mit Nachweisen | [Testprotokoll](../nachweise/testprotokoll.md) |
| Run Guide (wie starte ich das Projekt) | Kapitel 14.2, README der Repositories |
