# Umsetzung im Detail

Diese Seite ergänzt [Kapitel 10 der Projektdokumentation](../projektdokumentation.md#10-umsetzung). Dort steht, was ich gebaut habe und warum. Hier stehen die Einstellungen, Ursachen und Fehler, die man zum Nachprüfen braucht.

## Repository und Arbeitsregeln

Gehört zu Kapitel 10.1, Story CI-3 und CI-5. Die Regeln stehen in der `CONTRIBUTING.md` des RDG-Repositorys, die Pull-Request-Vorlage fragt sie als Checkliste ab.

| Regel | Umsetzung |
| --- | --- |
| Ablauf | Issue, Branch `<type>/<slug>` von `main`, Commits, Pull Request, grüne CI, Review, Merge |
| Commits und PR-Titel | Conventional Commits, z.B. `fix(api): return 412 on stale ETag` |
| Merge | Squash als Standard, Branches werden nach dem Merge gelöscht |
| Prüfung vor dem Merge | Grüne CI und Self-Review. Ein Pflicht-Approval würde mich als einzigen Maintainer blockieren. Pull Requests des Agenten merge immer ich |
| Versionen | SemVer, Release per Tag `vMAJOR.MINOR.PATCH` auf `main` |

*Tabelle A1: Arbeitsregeln im RDG-Repository*

Das Ruleset für `main` liegt als Code im Repository ([`.github/rulesets/main.json`](https://github.com/RuminahuiM/rdg/blob/main/.github/rulesets/main.json)).

| Regel | Einstellung |
| --- | --- |
| Änderungen an `main` | nur über Pull Request |
| Pflicht-Checks | alle 6 CI-Jobs |
| Pflicht-Freigaben | keine, weil GitHub die Freigabe des eigenen Pull Requests nicht erlaubt |
| Force-Push und Löschen | blockiert |
| Ausnahmen (Bypass) | keine, auch nicht für mich als Owner |

*Tabelle A2: Ruleset für main*

Den Import der JSON-Datei hat GitHub zuerst abgelehnt, weil die Felder `source_type` und `source` fehlten. Der Nachweis ist T-01: Ein Pull Request mit einem absichtlich fehlschlagenden Test wird rot, und GitHub verweigert den Merge.

## CI-Pipeline

Gehört zu Kapitel 10.2, Story CI-4 und Finding F-001. Wo die Ursache nicht aus dem Log ersichtlich war, habe ich mit einem temporären Diagnose-Lauf direkt auf dem Runner geprüft, wie sich die Werkzeuge verhalten.

| Job | Ursache | Lösung | Pull Request |
| --- | --- | --- | --- |
| `powershell lint` | 7 Warnungen von PSScriptAnalyzer (Einrückung, Leerzeichen, Klammern, Name im Plural, Parameter nur im Scriptblock benutzt) | Code an die Regeln angepasst | [#8](https://github.com/RuminahuiM/rdg/pull/8) |
| `infra` | `tofu fmt` scheiterte an einer Zeile nach einem Kommentar | Formatierung korrigiert | [#10](https://github.com/RuminahuiM/rdg/pull/10) |
| `web` | Ein E2E-Test hing von der Tageszeit ab; die Browser-Pakete liessen sich über apt nicht installieren | Test mit fester Uhrzeit; Browser ohne apt-Pakete | [#11](https://github.com/RuminahuiM/rdg/pull/11), [#15](https://github.com/RuminahuiM/rdg/pull/15) |
| `engine` | 29 von 591 Tests rot: Pester 5.7 packt eine einzelne Liste nicht mehr aus (22), eine Closure sah eine Variable nicht (4, dazu 2 Folgefehler), Datumswerte wurden beim Einlesen umgewandelt (2). Dazu ein echter Fehler: `Test-Json` meldet hinter `$ref` und `allOf` keine Details, die API nannte das falsche Feld | Tests angepasst; Schema wird vor der Prüfung aufgelöst, neue Tests gegen alle 17 API-Beispiele | [#9](https://github.com/RuminahuiM/rdg/pull/9) |

*Tabelle A3: Ursachen der roten CI-Jobs*

- **Falsche Spur:** Ich vermutete zuerst die neuere PowerShell auf dem Runner (7.6 statt 7.4). Mit 7.4 waren die Fehler identisch. Dabei fiel auf, dass der Support für 7.4 am 10.11.2026 endete (F-006).
- **Zweite Prüfung:** Der E2E-Test akzeptierte zuerst "today" und "yesterday" und war damit schwächer. Jetzt prüft er mit fester Uhrzeit den genauen Text. Das Auflösen des Schemas hat zuerst alle Teile zusammengeführt; jetzt nur noch, wo sich die Bedeutung nicht ändert.
- **Offen:** Fehler in verschachtelten Objekten meldet die API weiterhin ohne Feldnamen (F-007).

## Testumgebung und Installation

Gehört zu Kapitel 10.3, Stories DEP-1 und DEP-2.

| Bestandteil | Umsetzung |
| --- | --- |
| Tenant | Tenant von Rumi Designs, Admin-Konto mit MFA |
| Lizenz | 1 × Exchange Online (Plan 1), monatlich kündbar |
| Azure-Abo | Azure Plan mit Abrechnung nach Verbrauch |
| Budget-Alarm | 20 CHF pro Monat, Mail bei 80 % und 100 % |
| Testbenutzer | `rdgtest01` bis `rdgtest15`, erfunden, mit Abteilung, Ort und Erweiterungsattributen; ohne Anmeldung |

*Tabelle A4: Testumgebung*

| Kostenpunkt | Pro Monat |
| --- | --- |
| Exchange Online (Plan 1) | 4.05 CHF |
| Azure (Schätzung aus dem Design) | ca. 27 USD |
| Budget-Grenze für das Abo | 20 CHF |

*Tabelle A5: Kosten der Testumgebung*

Die Schätzung liegt bewusst über der Budget-Grenze, damit der Alarm früh zeigt, ob die echten Kosten tiefer sind. Tenant- und Abo-IDs stehen nicht im Repository.

Was beim Einrichten und bei der Installation auffiel:

- **Resource Provider:** Ein neues Abo muss Azure-Dienste erst registrieren, für den Budget-Alarm war das `Microsoft.Insights`.
- **Gäste:** Microsoft blockiert Gast-Einladungen in neuen Tenants eine Zeit lang. Die Gäste sind für die Tests nicht nötig.
- **Testdaten-Skripte:** Abgelehnte Einladungen zählten als Erfolg, und die Testbenutzer passten nicht zum Skript für die Testgruppen ([RDG-PR #21](https://github.com/RuminahuiM/rdg/pull/21)).
- **Region:** West Europe nimmt keine neuen Kunden mehr an. RDG läuft in `switzerlandnorth`, nur das statische Frontend in `eastus2`. Der Bootstrap prüft die Region jetzt vorher ([RDG-PR #22](https://github.com/RuminahuiM/rdg/pull/22)).
- **Abgebrochenes Apply:** Während einer Störung bei Microsoft brach das Apply beim Key Vault ab. OpenTofu wollte den halb angelegten Vault ersetzen, der Schutz `prevent_destroy` verhinderte das. Der Ausweg steht jetzt im Install Guide ([RDG-PR #24](https://github.com/RuminahuiM/rdg/pull/24)).

## Login per OIDC

Gehört zu Kapitel 10.3, Story DEP-3. Azure tauscht das OIDC-Token von GitHub gegen ein Zugriffstoken, wenn das Subject zur Vertrauensregel (Federated Credential) der Pipeline-Identität passt. Das Subject ist die GitHub-Umgebung `test`; für Repositories ab dem 15.07.2026 enthält es die festen IDs von Konto und Repository (`repo:RuminahuiM@<ID>/rdg@<ID>:environment:test`).

- **Kurze Tokens:** Die Tokens von GitHub gelten nur wenige Minuten, ein Deployment dauert länger. `Deploy-Rdg.ps1` holt darum in jedem Schritt ein frisches Token, OpenTofu holt sich seine selbst.
- **Rechte:** Die Pipeline-Identität hat nur Rechte auf die Ressourcengruppe von RDG und auf den State.
- **Notzugang:** Bei der ersten Installation von Hand habe ich mir selbst Schreibrechte auf den State gegeben. Ohne sie hätte ich den Key Vault nach dem abgebrochenen Apply nicht entsperren können. Das Risiko ist klein, weil das Konto ohnehin Owner des Abos und mit MFA geschützt ist.

## Workflows

Gehört zu Kapitel 10.3, Stories DEP-4, DEP-5 und DEP-6.

| Workflow | Aufgabe |
| --- | --- |
| `build.yml` | baut das Paket `rdg-<version>.zip` einmal, mit Prüfsummen |
| `deploy.yml` | prüft die Prüfsumme, schreibt die Settings aus der GitHub-Umgebung und führt Plan, Apply, Code, Web-App und Smoke-Test aus |
| `deploy-test.yml` | startet nach grüner CI auf `main`, Version `<nächste>-dev.<Lauf>`, dann Build und Deploy in die Umgebung `test` |
| `release.yml` | startet mit einem Tag `vX.Y.Z`: CI, Build, Deploy in die Testumgebung, Warten auf meine Freigabe (Umgebung `release`), dann Veröffentlichung mit Attestierung |

*Tabelle A6: Workflows für Deployment und Release*

Die Settings der Testumgebung (Tenant, Abo, Namen) stehen als Variablen in der GitHub-Umgebung `test`, nicht im öffentlichen Repository. Die Umgebung nimmt nur `main` und Release-Tags an, und es läuft immer nur ein Deployment gleichzeitig.

## Erste Deployments

Gehört zu Kapitel 10.3. Bis zum ersten grünen Lauf am 12.12.2026 brauchte es fünf Anläufe. Drei Fehler konnte kein Test vorher finden:

| Lauf | Fehler | Ursache | Behebung |
| --- | --- | --- | --- |
| 1 | `tofu init` bricht ab | Der Schlüssel für die State-Verschlüsselung las das OIDC-Flag nicht aus der Umgebung (im Quellcode von OpenTofu 1.12.6 nachgeprüft) | eigene Variable ([RDG-PR #29](https://github.com/RuminahuiM/rdg/pull/29)) |
| 2 | gewollter Stopp vor dem Apply | Der Wechsel der Pipeline-Identität ersetzt eine Rollenzuweisung | Plan gelesen, bewusst freigegeben (T-09) |
| 3 | Code-Upload scheitert | Die Function App antwortet nach dem Neustart kurz mit "BadGateway" | Retry erweitert ([RDG-PR #31](https://github.com/RuminahuiM/rdg/pull/31)) |
| 4 | erneuter Stopp | Azure verliert die Parameter der 8 Zeitplan-Verknüpfungen | Verknüpfungen ohne Parameter ([RDG-PR #32](https://github.com/RuminahuiM/rdg/pull/32)) |
| 5 | alles grün | | T-03 |

*Tabelle A7: Fehler aus den ersten Deployments*

Beim ersten Release `v0.1.0` am 13.12. scheiterte der erste CI-Versuch an einem wackligen Unit-Test. Ich habe den Lauf neu gestartet und den Test repariert ([RDG-PR #35](https://github.com/RuminahuiM/rdg/pull/35)).

## Erster Lauf des KI-Agenten

Gehört zu Kapitel 10.4, Stories AI-1 und AI-9.

| Schritt | Ergebnis |
| --- | --- |
| Start | Label `auto-maintain` um 14:10 gesetzt, der Gate-Job lässt den Lauf zu |
| Arbeit des Agenten | Claude Sonnet 5.5, 15 Runden, 77 Sekunden; der ganze Job knapp 3 Minuten |
| Ergebnis | [RDG-PR #36](https://github.com/RuminahuiM/rdg/pull/36) um 14:13: 6 Dateien, Tests für Admin, Reader und eine fehlgeschlagene Anfrage, Design-Doc nachgeführt, Vorlage ausgefüllt |
| Regeln | Eigener Branch, keine verbotene Datei, kein Werkzeug verweigert; im Pull Request steht, welche Prüfungen er ausgeführt hat und welche nicht |
| CI | Alle Jobs grün; die 51 Unit-Tests stimmen mit seiner Angabe überein |
| Verbrauch | Über das Abo; zu API-Preisen wären es rechnerisch 0.25 USD |
| Deployment | Gemergt um 14:41, um 14:52 als `0.1.1-dev.9` in der Testumgebung ([Lauf 49117029739](https://github.com/RuminahuiM/rdg/actions/runs/49117029739)) |

*Tabelle A8: Erster Durchlauf des KI-Agenten*

## Grenzen des KI-Agenten

Gehört zu Kapitel 10.5, Stories SEC-1, SEC-2 und SEC-3.

| Grenze | Umsetzung |
| --- | --- |
| Wer den Agenten starten kann | Nur das Ereignis "Label `auto-maintain` gesetzt", nur auf offene Issues von mir und nur, wenn ich das Label setze. Die Prüfung läuft als eigener Job vor dem Agenten (`Test-AgentTrigger.ps1`), abgesichert mit Pester-Tests auf nachgebauten Ereignissen. Kommentare und `@claude` lösen nichts aus |
| Rechte des Jobs | `contents`, `pull-requests` und `issues` schreibend, dazu `id-token` für die Claude GitHub App. Keine GitHub-Umgebung, kein Azure-Login |
| Werkzeuge | Dateien lesen und ändern, die Prüfungen des Repositorys als feste Befehle. Gesperrt: Workflows, Bootstrap, Infrastruktur, Deployment, Lizenz, `CLAUDE.md`, die eigene Prüfung und Abhängigkeiten; kein Web-Zugriff |
| Grenzen pro Lauf | 60 Runden, 45 Minuten, immer nur ein Lauf |
| `main` | Ruleset: nur per Pull Request mit grüner CI, auch für den Agenten (T-02, T-08) |

*Tabelle A9: Grenzen des KI-Agenten*
