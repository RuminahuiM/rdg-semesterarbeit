# Glossar

Alphabetisch sortiert, wird laufend ergänzt.

| Begriff | Erklärung |
| --- | --- |
| ADR | Architecture Decision Record: kurze Dokumentation einer Architekturentscheidung mit Kontext, Optionen, Entscheidung und Folgen |
| Agent (KI-Agent) | Sprachmodell, das in mehreren Schritten Werkzeuge benutzt, z.B. Code ändert, Tests ausführt und einen Pull Request erstellt |
| Akzeptanzkriterien | Prüfbare Bedingungen, die eine einzelne Story erfüllen muss |
| Attestierung | Signierter Nachweis, wo und wie ein Paket gebaut wurde (Build Provenance). Lässt sich mit `gh attestation verify` prüfen |
| auto-maintain | Label, mit dem ich ein Issue an den KI-Agenten übergebe |
| Branch-Schutz | Regel auf GitHub, die direkte Pushes auf `main` verhindert und für einen Merge eine grüne CI verlangt |
| Burn-up-Chart | Diagramm, das über die Zeit zeigt, wie viele Story Points erledigt sind und wie gross der Umfang ist |
| CI/CD | Continuous Integration und Continuous Delivery: Änderungen werden automatisch getestet, gebaut und ausgeliefert |
| CodeQL | Werkzeug von GitHub, das den Code auf Sicherheitslücken untersucht (Code Scanning) |
| Continuous Deployment | Jede geprüfte Änderung geht ohne Freigabe von Hand bis in Produktion. RDG nutzt stattdessen Continuous Delivery mit Freigabe |
| Conventional Commits | Feste Form für Commit-Nachrichten, z.B. `feat: ...` oder `fix: ...` |
| Definition of Done (DoD) | Qualitäts-Checkliste, die für alle Stories gilt |
| Definition of Ready (DoR) | Bedingungen, damit eine Story in einen Sprint aufgenommen werden kann |
| Dependabot | Dienst von GitHub, der vor bekannten Sicherheitslücken in Abhängigkeiten warnt |
| Dynamische Gruppe | Gruppe in Microsoft Entra ID, deren Mitglieder automatisch nach einer Regel bestimmt werden |
| Epic | Grosse Anforderung, die in mehrere Stories aufgeteilt wird. Hier gibt es ein Epic pro Ziel |
| Excessive Agency | Risiko, dass ein KI-System mehr Rechte hat als nötig und dadurch Schaden anrichten kann (OWASP LLM06) |
| Feature-Freeze | Zeitpunkt, ab dem keine neuen Funktionen mehr umgesetzt werden |
| Federated Credential | Vertrauensregel in Microsoft Entra ID, die ein OIDC-Token von GitHub nur für ein bestimmtes Repository und eine bestimmte Umgebung annimmt |
| Gantt-Chart | Zeitplan, in dem Aufgaben und Termine als Balken über einem Kalender stehen |
| Gate-Job | Eigener Job vor dem KI-Agenten, der prüft, ob Issue und Label von mir stammen. Nur dann startet der Agent |
| GitHub Actions | Automatisierung von GitHub, mit der Workflows bei Ereignissen wie Push, Pull Request oder Issue laufen |
| GitHub Flow | Branching-Strategie: kurzer Branch pro Änderung, Pull Request, Merge auf `main` |
| GitHub-Umgebung (Environment) | Ziel für Deployments in GitHub Actions mit eigenen Variablen und Schutzregeln, z.B. erlaubte Branches oder eine Freigabe von Hand |
| Human in the Loop | Ein Mensch prüft und entscheidet an festen Stellen eines automatischen Ablaufs |
| Increment | Summe der fertigen Stories eines Sprints, potenziell auslieferbar |
| Kanban-Board | Board mit Spalten wie ToDo, In Progress und Done, das zeigt, wo jede Aufgabe steht |
| Least Privilege | Prinzip, dass jede Komponente nur die Rechte bekommt, die sie wirklich braucht |
| MoSCoW | Priorisierung in must, should, could und won't |
| MVP, MLP, MMP | Minimum Viable, Lovable und Marketable Product: Releases am Ende der drei Sprints |
| OAuth-Token (Claude) | Zugangsschlüssel zu meinem Claude-Abo, mit dem der KI-Agent in GitHub Actions läuft. Liegt nur als Repository-Secret |
| OIDC (OpenID Connect) | Verfahren, mit dem sich ein Workflow ohne gespeichertes Passwort ein kurzlebiges Token holt |
| OpenTofu | Open-Source-Werkzeug für Infrastructure as Code, Abspaltung von Terraform |
| Plan und Apply | Bei OpenTofu zeigt der Plan, was sich ändern würde. Erst mit Apply wird die Änderung ausgeführt |
| Prompt Injection | Versteckte Anweisung in einem Text (z.B. in einem Issue), die eine KI zu einer ungewollten Aktion bringen soll |
| Pull Request | Vorschlag, Änderungen aus einem Branch in `main` zu übernehmen, mit Prüfung vor dem Merge |
| RDG | Real Dynamic Groups: das Tool, um das es in dieser Arbeit geht |
| Renovate | Bot, der Abhängigkeiten aktuell hält und dafür Pull Requests eröffnet |
| Repository-Secret | Verschlüsselt gespeicherter Wert in GitHub, z.B. ein Token. Workflows können ihn lesen, im Code steht er nie |
| Risiko-Matrix | Raster aus Wahrscheinlichkeit und Auswirkung, in das jedes Risiko eingeordnet wird; je höher beides, desto dringender |
| Ruleset | Regelsatz von GitHub für Branches oder Tags, z.B. Merge auf `main` nur per Pull Request mit grüner CI. Die neuere Form des Branch-Schutzes |
| Runbook | Skript in Azure Automation, das RDG nach Zeitplan ausführt |
| Runner | Virtuelle Maschine von GitHub, auf der ein Workflow-Job läuft. Sie wird nach jedem Lauf verworfen |
| SemVer | Semantic Versioning: Versionsnummern der Form MAJOR.MINOR.PATCH |
| Service Principal | Identität einer Anwendung in Microsoft Entra ID, hier die Identität der Pipeline in Azure |
| Smoke-Test | Kurzer Test nach einem Deployment, ob die wichtigsten Teile laufen |
| Sprint | Feste Zeitbox, in der ein Increment entsteht |
| Squash-Merge | Merge, bei dem alle Commits eines Pull Requests zu einem einzigen Commit auf `main` zusammengefasst werden |
| State (OpenTofu) | Datei, in der OpenTofu festhält, welche Ressourcen es verwaltet. Bei RDG ist sie verschlüsselt |
| Story Points | Relative Schätzung des Aufwands einer Story, hier nach Fibonacci |
| Test-Tenant | Eigene Microsoft-365-Umgebung nur für Tests, ohne produktive Daten |
| Velocity | Erledigte Story Points pro Sprint |
