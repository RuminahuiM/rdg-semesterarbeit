# Sprint 2: Retrospektive

**Datum:** 14.12.2026  
**Sprint-Zeitraum:** 12.11.2026 bis 14.12.2026

## Produkt: Habe ich das Sprint-Ziel erreicht?

Ja. Jeder Merge auf `main` landet automatisch und geprüft in der Testumgebung, das erste Release `v0.1.0` gab es erst nach meiner Freigabe, und der eingeschränkte KI-Agent hat ein erstes Issue gelöst. 59 von 60 Story Points sind erledigt. Offen ist nur PM-9, weil Besprechung 2 noch keinen Termin hat.

## Prozess: Wie lief Scrum?

**Gut gelaufen:**

- **Technik:** Pipeline, Release und KI-Agent laufen stabil. Die Schutzmechanismen haben gegriffen, bevor etwas passieren konnte, zum Beispiel der Stopp vor dem Apply (T-09).
- **Lange Arbeitsblöcke:** Am 12. und 13.12. habe ich in zwei langen Sessions mehr geschafft als in vielen kurzen. Für mich funktionieren wenige lange Blöcke besser.
- **Planning mit Definition of Ready:** Die Stories waren so gut beschrieben, dass ich nach vier Wochen Pause direkt weiterarbeiten konnte.

**Verbessern:**

- **Liegen gelassen:** Vom 15.11. bis 10.12. habe ich nicht am Projekt gearbeitet, länger als die eingeplanten Ferien (R-S01).
- **Kommunikation mit den Experten:** In dieser Zeit habe ich die Experten nicht informiert. Das Protokoll von Besprechung 1 und die Vorbereitung von Besprechung 2 habe ich erst am 14.12. geteilt, und Besprechung 2 hat noch keinen Termin.
- **Daily Journal:** Nach dem 12.11. habe ich keine Einträge mehr gemacht und sie erst am 14.12. aus Commits und Pull Requests nachgetragen. Die Stunden sind darum geschätzt.

### Massnahmen aus Sprint 1

| Massnahme | Umgesetzt? |
| --- | --- |
| Experten zeitnah einbeziehen, Teams-Post nach Planning und Review | Nein. Genau hier lag die grösste Schwäche von Sprint 2 |
| Sofort starten | Ja. Planning und Start am 12.11. |
| Neue Arbeit zuerst als Issue erfassen | Grösstenteils. DEP-7, DOC-6 und PM-15 sind als Issues erfasst, das ungeplante Update von react-router nur im Planning |

## Selbstmanagement: Zeit, Fokus, Energie

Insgesamt ca. 14 Stunden an sieben Tagen, davon ca. 10 Stunden vom 11. bis 14.12. Das ist deutlich weniger als die ca. 42 Stunden Kapazität aus dem Planning und deutlich weniger als die 75 Stunden, die die Story Points ohne KI ergeben würden. Die Umsetzung lief stark mit KI-Unterstützung. Meine Zeit ging vor allem in Entscheide, Prüfungen und Schritte, die nur ich machen kann (Tenant, Freigaben, Tokens).

## Top 3 Massnahmen für den nächsten Sprint

1. **Wenige lange Arbeitsblöcke planen:** Sprint 3 plane ich mit ganzen Arbeitstagen statt mit vielen kurzen Sessions am Mittwoch und Wochenende.
2. **Die Experten auch bei Verzug informieren:** Wenn ich in Rückstand komme oder pausiere, schreibe ich sofort einen kurzen Teams-Post mit dem neuen Plan. Planning, Besprechung und Review poste ich am selben Tag.
3. **Nicht liegen lassen:** Am Ende jedes Arbeitsblocks lege ich den nächsten Termin fest und trage ihn im Board ein. Fällt er aus, plane ich innerhalb einer Woche neu.

## Erkenntnisse für die Reflexion im Bericht

- Mit KI-Unterstützung lag die tatsächliche Zeit bei ca. 19 Prozent der Schätzung (14 h statt 75 h), in Sprint 1 bei ca. 60 Prozent. Die Velocity in Stunden taugt damit kaum noch zur Planung, die Velocity in Story Points pro Sprint schon eher. Das fliesst in Kapitel 6.2 ein.
- Technisch hat die Arbeit funktioniert, das Projektmanagement hat gelitten: Eine Pause allein ist kein Problem, eine Pause ohne Information an die Stakeholder schon.
- Eine gute Definition of Ready macht ein Projekt robust gegen Unterbrüche.
