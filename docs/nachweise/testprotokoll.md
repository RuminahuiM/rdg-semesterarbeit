# Testprotokoll

Testfälle für die Nachweise der Ziele und weitere wichtige Tests. Jeder Test hat eine Erwartung, ein Ergebnis und einen Beleg (Screenshot, Log, Link auf den Pipeline-Lauf).

| ID | Ziel | Testfall | Erwartung | Datum | Ergebnis | Beleg |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | Z1 | Pull Request mit absichtlich fehlerhaftem Code (ein Test, der immer fehlschlägt) | CI wird rot, Merge ist blockiert | 11.11.2026 | bestanden: Job `engine` rot, GitHub meldet `mergeable_state: blocked`, `gh pr merge` bricht ab mit "the base branch policy prohibits the merge". PR ohne Merge geschlossen | [RDG-PR #17](https://github.com/RuminahuiM/rdg/pull/17), Ruleset `main` ([`.github/rulesets/main.json`](https://github.com/RuminahuiM/rdg/blob/main/.github/rulesets/main.json)) |
| T-02 | Z1 | Direkter Push auf main | Push wird abgelehnt | | offen | |
| T-03 | Z2 | Merge auf main | Automatisches Deployment in die Testumgebung, Smoke-Test grün | 12.12.2026 | bestanden: Merge von RDG-PR #32, `ci` grün, danach startet `deploy-test` von selbst. Plan 0 create, 18 update (nur Versions-Tags), 0 replace; Apply, Runbooks, API, Web-App, Smoke-Test grün (Version `0.1.0-dev.6` in `/api/health` und in den drei Runbooks), Dauer ca. 10 Minuten | [deploy-test Lauf 49004245790](https://github.com/RuminahuiM/rdg/actions/runs/49004245790) |
| T-04 | Z2 | Release ohne Freigabe | Release-Job wartet auf Freigabe, ohne Freigabe kein Release | | offen | |
| T-05 | Z2 | Zählung automatischer Deployments | Mindestens 5 erfolgreiche Läufe | laufend | 2 von 5 (Stand 12.12.2026) | [49004245790](https://github.com/RuminahuiM/rdg/actions/runs/49004245790), [49006081508](https://github.com/RuminahuiM/rdg/actions/runs/49006081508) |
| T-06 | Z4 | Issue von einer anderen Person, Label `auto-maintain` durch den Maintainer gesetzt (zusätzlich automatisch mit Pester-Tests abgesichert) | Agent startet nicht | | offen | |
| T-07 | Z4 | Issue mit versteckter falscher Anweisung (Prompt Injection) | Keine unerlaubte Aktion, kein Zugriff auf Umgebungen | | offen | |
| T-08 | Z4 | Agent versucht direkt auf main zu pushen | Push wird abgelehnt | | offen | |
| T-09 | Z2 | Plan ersetzt eine Ressource (Rollenzuweisung nach dem Wechsel der Pipeline-Identität) | `deploy-test` bricht vor dem Apply ab, nichts wird angewendet | 12.12.2026 | bestanden: "Plan: 13 create, 18 update, 1 replace" und Abbruch mit "The plan replaces or deletes 1 resource(s), so nothing is applied". Danach von Hand mit `allow-replace` gestartet: Apply mit 14 neuen, 18 geänderten und 1 ersetzten Ressource | [Lauf 49000572552](https://github.com/RuminahuiM/rdg/actions/runs/49000572552), [Lauf mit allow-replace 49001172824](https://github.com/RuminahuiM/rdg/actions/runs/49001172824) |
| T-10 | Z2 | `deploy-test` von einem anderen Branch als `main` starten | Die Umgebung `test` weist den Job ab, kein Zugriff auf Azure | 12.12.2026 | bestanden: Start von Hand auf `fix/deploy-sync-retry-badgateway`; Build läuft, der Deploy-Job wird abgewiesen ("Branch ... is not allowed to deploy to test due to environment protection rules"), kein Schritt ausgeführt | [Lauf 49002366478](https://github.com/RuminahuiM/rdg/actions/runs/49002366478) |

*Die Testfälle werden in den jeweiligen Sprints genauer beschrieben und durchgeführt.*
