"""Build all diagrams of the documentation into docs/assets/diagrams/.

Usage: python scripts/diagrams/build.py [name ...]
Each function below draws one figure. The figure numbers and captions live in
the Markdown pages, not here, so renumbering never needs a rebuild.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kit import Diagram  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "docs" / "assets" / "diagrams"
DIAGRAMS = {}


def diagram(fn):
    DIAGRAMS[fn.__name__.replace("_", "-")] = fn
    return fn


# --- Teil B: Architektur -------------------------------------------------------

@diagram
def architektur(name):
    d = Diagram(name, 760, 400, "Architektur von RDG",
                "Der IT-Admin arbeitet in der Web-App. Web-App, API, Sync, Engine, Datenbank und "
                "Key Vault laufen in Azure im Tenant der Firma. API und Sync nutzen dieselbe Engine, "
                "die die Gruppen in Microsoft 365 pflegt.")
    d.node(20, 150, 120, 100, "IT-Admin", "pflegt Regeln", key=1, ic="md-account",
           ic_color="var(--d-ink,#1f2328)", align="center")
    d.zone(160, 20, 430, 360, "Azure, im Tenant der Firma", ic="azure-resource-groups")
    d.node(180, 62, 185, 72, "Web-App", "Regeln bauen, Vorschau", key=2, ic="azure-static-apps")
    d.node(180, 166, 185, 72, "API", "prüft und speichert", key=3, ic="azure-function-apps")
    d.node(390, 62, 180, 72, "Sync", "alle 15 Minuten", key=4, ic="azure-automation-accounts")
    d.node(390, 166, 180, 72, "Engine", "rechnet die Mitglieder", role="gold", key=5, sw=2)
    d.node(180, 284, 185, 72, "Datenbank", "Regeln und Verlauf", key=6, ic="azure-azure-cosmos-db")
    d.node(390, 284, 180, 72, "Key Vault, Monitor", "Schlüssel und Alarme", key=7, ic="azure-key-vaults")
    d.zone(605, 100, 145, 230, "Microsoft 365", role="plum")
    d.node(620, 138, 115, 84, "Entra ID", key=8, ic="azure-azure-active-directory", align="center")
    d.node(620, 232, 115, 84, "Exchange Online", key=8, ic="md-email-outline",
           ic_color="var(--d-plum,#6a2c91)", align="center")
    d.line([(140, 200), (150, 200), (150, 98), (176, 98)])
    d.line([(272, 134), (272, 162)])
    d.line([(365, 202), (386, 202)])
    d.line([(480, 134), (480, 162)])
    d.line([(272, 238), (272, 280)])
    d.line([(450, 238), (450, 258), (330, 258), (330, 280)])
    d.line([(570, 202), (601, 202)], "plum")
    return d


@diagram
def weg_einer_aenderung(name):
    d = Diagram(name, 760, 400, "Der Weg einer Änderung",
                "Acht Stationen vom Issue bis zum Release. Automatische Schritte sind weiss, die zwei "
                "Stellen, an denen ich als Mensch entscheide, violett: Review mit Merge und Freigabe.")
    w, h, gap = 162, 108, 24
    xs = [20 + i * (w + gap) for i in range(4)]
    y1, y2 = 72, 250
    row1 = [("Issue", "Aufgabe oder Fehler", "si-github", "card"),
            ("Änderung", "vom KI-Agenten oder von mir", "md-robot-outline", "card"),
            ("Pull Request", "Vorschlag zur Übernahme", "md-source-branch", "card"),
            ("CI", "6 Prüfungen, sonst kein Merge", "si-githubactions", "card")]
    row2 = [("Review und Merge", "ich entscheide", "md-account", "plum"),
            ("Testumgebung", "Deployment mit Smoke-Test", "md-flask-outline", "card"),
            ("Freigabe", "ich gebe das Release frei", "md-shield-check-outline", "plum"),
            ("Release", "genau das getestete Paket", "md-rocket-launch-outline", "gold")]
    color = {"card": "var(--d-ink,#1f2328)", "plum": "var(--d-plum,#6a2c91)", "gold": "var(--d-gold-ink,#5c4200)"}
    for i, (t, s, ic, role) in enumerate(row1):
        d.node(xs[i], y1, w, h, t, s, role=role, key=i + 1, ic=ic, ic_color=color[role], align="center")
    for i, (t, s, ic, role) in enumerate(row2):
        x = xs[3 - i]
        d.node(x, y2, w, h, t, s, role=role, key=i + 5, ic=ic, ic_color=color[role], align="center",
               sw=2 if role == "plum" else 1.2)
    for i in range(3):
        d.line([(xs[i] + w, y1 + h / 2), (xs[i + 1] - 4, y1 + h / 2)])
        d.line([(xs[3 - i], y2 + h / 2), (xs[2 - i] + w + 4, y2 + h / 2)])
    d.line([(xs[3] + w / 2, y1 + h), (xs[3] + w / 2, y2 - 4)])
    # step numbers
    for i in range(4):
        for row, n in ((y1, i + 1), (y2, 8 - i)):
            d.circle(xs[i] + 4, row + 4, 11, "gold" if True else "card")
            d.text(xs[i] + 4, row + 4.5, str(n if row == y1 else n), "xs", "var(--d-gold-ink,#5c4200)",
                   "middle", weight=700)
    # return path: CI red or review not ok -> back to the author
    rx = xs[1] + w / 2
    d.curve(f"M{xs[3] + w / 2:.1f} {y1} C{xs[3] + w / 2:.1f} 34 {rx:.1f} 34 {rx:.1f} {y1 - 4}", "bad dash")
    d.text((xs[3] + w / 2 + rx) / 2, 18, "CI rot oder Review nicht ok: zurück an den Autor", "xs",
           "var(--d-bad,#c8382f)", "middle", weight=600)
    # legend
    ly = 384
    d.rect(20, ly - 8, 16, 16, "card", r=4)
    d.text(42, ly, "automatisch", "xs", "var(--d-sub,#5b616b)")
    d.rect(140, ly - 8, 16, 16, "plum", r=4, sw=2)
    d.text(162, ly, "ich entscheide", "xs", "var(--d-sub,#5b616b)")
    # travelling token along the line of stations
    p = (f"M{xs[0] + w / 2} {y1 + h / 2} L{xs[3] + w / 2} {y1 + h / 2} L{xs[3] + w / 2} {y2 + h / 2} "
         f"L{xs[0] + w / 2} {y2 + h / 2}")
    d.token(p, dur=9)
    return d


@diagram
def gesamtbild(name):
    d = Diagram(name, 760, 430, "Gesamtbild: GitHub, Azure und der KI-Agent",
                "Ich arbeite in GitHub. GitHub Actions prüft jede Änderung, startet den KI-Agenten und "
                "deployt per OIDC ohne Secret in die Testumgebung in Azure. Claude läuft über mein Abo.")
    d.node(20, 52, 95, 96, "Ich", "Maintainer", key=1, ic="md-account", ic_color="var(--d-ink,#1f2328)",
           align="center")
    d.zone(135, 20, 350, 390, "GitHub", ic="si-github")
    d.node(150, 60, 150, 72, "Repository rdg", "main geschützt", key=2)
    d.node(320, 60, 150, 72, "Renovate", "Updates als PR", key=3, ic="si-renovate",
           ic_color="var(--d-ink,#1f2328)")
    d.icon("si-githubactions", 150, 151, 18, "var(--d-sub,#5b616b)")
    d.text(176, 160, "ACTIONS", "h", "var(--d-sub,#5b616b)")
    d.node(150, 178, 150, 72, "CI", "6 Prüfungen pro PR", key=4)
    d.node(320, 178, 150, 72, "auto-maintain", "KI-Agent auf mein Issue", key=5, role="gold")
    d.node(150, 264, 320, 62, "deploy-test und release", "nach jedem Merge und bei jedem Tag", key=6)
    d.node(150, 340, 320, 56, "GitHub Pages", "Doku von RDG und dieser Arbeit", key=7,
           ic="si-materialformkdocs", ic_color="var(--d-ink,#1f2328)")
    d.zone(505, 20, 245, 120, "Anthropic", ic="si-claude")
    d.node(520, 56, 215, 68, "Claude", "Modell, über mein Abo", key=8, ic="si-claude",
           ic_color="#d97757")
    d.zone(505, 160, 245, 250, "Azure, Tenant Rumi Designs", ic="azure-resource-groups")
    d.node(520, 196, 215, 62, "Entra ID", "prüft das OIDC-Token", key=9, ic="azure-azure-active-directory")
    d.node(520, 268, 215, 62, "RDG Testumgebung", "Web-App, API, Sync, DB", key=10, ic="azure-function-apps")
    d.node(520, 340, 215, 56, "State", "Zustand von OpenTofu", key=11, ic="azure-storage-accounts")
    d.line([(115, 96), (146, 96)])
    d.line([(320, 96), (304, 96)])
    d.line([(275, 132), (275, 174)])
    d.line([(470, 214), (493, 214), (493, 90), (516, 90)], "gold")
    d.line([(470, 295), (495, 295), (495, 227), (516, 227)], "plum")
    d.pill(495, 260, "OIDC", "plum", "middle")
    d.line([(627, 258), (627, 264)])
    return d


# --- Teil A: Einleitung, Methodik, Planung ---------------------------------------

@diagram
def rdg_prinzip(name):
    d = Diagram(name, 760, 290, "RDG im Prinzip",
                "Oben: Eine dynamische Gruppe von Microsoft lässt sich an vielen Stellen nicht verwenden. "
                "Unten: RDG wertet dieselbe Regel selbst aus und schreibt echte Mitglieder in eine normale "
                "Gruppe, die überall funktioniert.")
    for row, (label, y) in enumerate((("MIT DYNAMISCHEN GRUPPEN VON MICROSOFT", 22), ("MIT RDG", 160))):
        d.text(20, y, label, "h", "var(--d-sub,#5b616b)")
    y1, y2, h = 40, 178, 86
    d.node(20, y1, 190, h, "Regel", 'z.B. Abteilung ist "Verkauf"', ic="md-account-group",
           ic_color="var(--d-ink,#1f2328)")
    d.node(250, y1, 200, h, "Dynamische Gruppe", "Mitglieder nur virtuell nach Regel")
    d.node(490, y1, 250, h, "Geht oft nicht", "Verteilerlisten, mail-aktivierte Gruppen, Defender, Ausnahmen",
           role="bad", ic="md-close-circle-outline", ic_color="var(--d-bad,#c8382f)")
    d.node(20, y2, 190, h, "Regel", "dieselbe Syntax wie bei Microsoft", ic="md-account-group",
           ic_color="var(--d-ink,#1f2328)")
    d.node(250, y2, 200, h, "RDG wertet aus", "alle 15 Minuten, mit Vorschau", role="gold", sw=2)
    d.node(490, y2, 250, h, "Echte Mitglieder", "die Gruppe funktioniert überall, wo normale Gruppen gehen",
           role="ok", ic="md-check-circle-outline", ic_color="var(--d-ok,#2f7a46)")
    for y in (y1, y2):
        d.line([(210, y + h / 2), (246, y + h / 2)])
    d.line([(450, y1 + h / 2), (486, y1 + h / 2)], "bad")
    d.line([(450, y2 + h / 2), (486, y2 + h / 2)], "ok")
    return d


@diagram
def stakeholder(name):
    d = Diagram(name, 760, 320, "Stakeholder",
                "Im Zentrum die Semesterarbeit. Links ich in allen drei Scrum-Rollen, oben die zwei Experten "
                "der TBZ, rechts der erste Anwender, unten die spätere Open-Source-Community.")
    cx, cy = 380, 158
    pts = {"ich": (130, 158), "pm": (190, 52), "dev": (570, 52), "kunde": (630, 158), "oss": (380, 270)}
    for x, y in pts.values():
        d.line([(cx, cy), (x, y)], arrow=False)
    d.node(280, 126, 200, 64, "RDG Semesterarbeit", "Semester 4, ITCNE25", role="gold", sw=2, align="center")
    d.node(20, 118, 220, 80, "Ich", "Product Owner, Scrum Master und Developer", ic="md-account",
           ic_color="var(--d-ink,#1f2328)")
    d.node(60, 14, 260, 76, "Corrado Parisi", "Experte Projektmanagement: sauberes agiles Vorgehen",
           role="plum", ic="md-account-tie", ic_color="var(--d-plum,#6a2c91)")
    d.node(440, 14, 260, 76, "Thanam Pangri", "Experte DevOps: fachlich korrekte Pipelines",
           role="plum", ic="md-account-tie", ic_color="var(--d-plum,#6a2c91)")
    d.node(520, 118, 220, 80, "Erster Anwender", "mein Arbeitgeber: RDG weiter nutzen, auch ohne mich",
           ic="md-account-group", ic_color="var(--d-ink,#1f2328)")
    d.node(240, 236, 280, 72, "Open-Source-Community", "später: verständliches, sicheres und gepflegtes Tool",
           ic="si-github", ic_color="var(--d-ink,#1f2328)")
    return d


@diagram
def scrum_zyklus(name):
    d = Diagram(name, 760, 270, "Scrum-Zyklus in der Solo-Anwendung",
                "Vom Product Backlog über Sprint Planning, Umsetzung, Review und Retrospektive. Das Review "
                "liefert ein Increment und mündet in die Besprechung mit den Experten, deren Feedback in "
                "den Backlog geht.")
    w, gap, y, h = 126, 22, 112, 78
    xs = [20 + i * (w + gap) for i in range(5)]
    items = [("Product Backlog", "im Board", "card"), ("Sprint Planning", "Ziel und Stories", "card"),
             ("Umsetzung", "Daily Journal", "gold"), ("Sprint Review", "Demo, Teams-Post", "card"),
             ("Retrospektive", "Top 3 Massnahmen", "card")]
    for i, (t, s_, role) in enumerate(items):
        d.node(xs[i], y, w, h, t, s_, role=role, align="center", sw=2 if role == "gold" else 1.2)
    for i in range(4):
        d.line([(xs[i] + w, y + h / 2), (xs[i + 1] - 4, y + h / 2)])
    d.node(150, 14, 280, 60, "Besprechung mit den Experten", "Feedback und Action Items", role="plum",
           align="center")
    d.node(560, 14, 180, 60, "Increment", "MVP, MLP, MMP", role="gold", align="center")
    rv = xs[3]
    d.line([(rv + 30, y), (rv + 30, 44), (434, 44)], "plum")
    d.line([(150, 44), (xs[0] + w / 2, 44), (xs[0] + w / 2, y - 4)], "plum")
    d.line([(rv + 100, y), (rv + 100, 78)], "gold")
    bx = xs[4] + w / 2
    d.line([(bx, y + h), (bx, 222), (xs[1] + w / 2, 222), (xs[1] + w / 2, y + h + 4)])
    d.text((bx + xs[1] + w / 2) / 2, 238, "nächster Sprint", "s", "var(--d-sub,#5b616b)", "middle")
    return d


# timeline helpers -----------------------------------------------------------------
import datetime as _dt  # noqa: E402


def _d(s):
    dd, mm, yy = s.split(".")
    return _dt.date(int(yy), int(mm), int(dd))


@diagram
def roadmap(name):
    d = Diagram(name, 760, 330, "Gantt-Chart mit Sprints, Releases, Terminen und Absenzen",
                "Zeitachse vom 26.10.2026 bis 27.01.2027 mit drei Sprints, den Releases MVP, MLP und MMP, "
                "den Besprechungen, dem Feature-Freeze, der Abgabe und den Ferien. Eine gestrichelte Linie "
                "markiert den 14.12.2026.")
    t0, t1 = _d("26.10.2026"), _d("31.01.2027")
    x0, x1 = 118, 744
    k = (x1 - x0) / (t1 - t0).days

    def X(s):
        return x0 + (_d(s) - t0).days * k

    rows = {"Sprints": 50, "Releases": 112, "Termine": 168, "Absenzen": 250}
    top, bottom = 22, 290
    # month grid
    for m in ("01.11.2026", "01.12.2026", "01.01.2027"):
        d.add(f'<line x1="{X(m):.1f}" y1="{top}" x2="{X(m):.1f}" y2="{bottom}" class="grid"/>')
    for lbl, m in (("November", "01.11.2026"), ("Dezember", "01.12.2026"), ("Januar", "01.01.2027")):
        d.text(X(m) + 6, top + 4, lbl, "xs", "var(--d-sub,#5b616b)")
    d.text(x0 + 2, top + 4, "Okt.", "xs", "var(--d-sub,#5b616b)")
    for lbl, y in rows.items():
        d.text(20, y, lbl.upper(), "h", "var(--d-sub,#5b616b)")
    # sprints
    sprints = [("Sprint 1, Z1", "26.10.2026", "12.11.2026", "gold"),
               ("Sprint 2, Z2 und Z4", "12.11.2026", "14.12.2026", "gold"),
               ("Sprint 3, Z3 und Z4", "15.12.2026", "22.01.2027", "ghost"),
               ("Ende", "23.01.2027", "27.01.2027", "zone")]
    for lbl, a, b, role in sprints:
        xa, xb = X(a), X(b) + k
        d.rect(xa + 1, rows["Sprints"] - 15, xb - xa - 2, 30, role if role != "ghost" else "gold", r=8,
               sw=1.5, dash=role == "ghost")
        if xb - xa > 60:
            d.text((xa + xb) / 2, rows["Sprints"], lbl, "xs", "var(--d-gold-ink,#5c4200)", "middle", weight=700)
        else:
            d.text((xa + xb) / 2, rows["Sprints"] + 26, "Abschluss", "xs", "var(--d-sub,#5b616b)", "middle")
    # releases
    for lbl, a in (("MVP", "12.11.2026"), ("MLP", "14.12.2026"), ("MMP", "22.01.2027")):
        x, y = X(a) + k / 2, rows["Releases"]
        d.add(f'<rect x="{x - 8:.1f}" y="{y - 8:.1f}" width="16" height="16" rx="3" transform="rotate(45 {x:.1f} {y:.1f})" '
              f'fill="var(--d-gold,#e3a400)" stroke="var(--d-gold,#e3a400)"/>')
        d.text(x + 15, y, lbl, "t", None)
    # appointments
    appts = [("Besprechung 1", "16.11.2026", "plum", 1), ("Besprechung 2 offen", "14.12.2026", "plum", 1),
             ("Feature-Freeze", "09.01.2027", "bad", -1), ("Besprechung 3", "22.01.2027", "plum", 1),
             ("Abgabe", "27.01.2027", "bad", -1)]
    for lbl, a, role, side in appts:
        x, y = X(a) + k / 2, rows["Termine"]
        d.circle(x, y, 7, role, 2)
        anchor = "middle"
        lx = x
        if lbl == "Feature-Freeze":
            anchor, lx = "end", x + 6
        if lbl == "Abgabe":
            anchor, lx = "end", x + 8
        if lbl == "Besprechung 3":
            anchor, lx = "end", x + 8
        if lbl.startswith("Besprechung 2"):
            anchor, lx = "start", x + 8
        d.text(lx, y + side * 22, lbl, "xs", "var(--d-ink,#1f2328)", anchor, weight=600)
    # absences
    for lbl, a, b in (("Ferien", "26.11.2026", "06.12.2026"), ("", "24.12.2026", "26.12.2026"),
                      ("", "31.12.2026", "02.01.2027")):
        xa, xb = X(a), X(b) + k
        d.rect(xa, rows["Absenzen"] - 12, xb - xa, 24, "zone", r=6, sw=1)
        if lbl:
            d.text((xa + xb) / 2, rows["Absenzen"], lbl, "xs", "var(--d-sub,#5b616b)", "middle", weight=600)
    d.text(X("25.12.2026") + k, rows["Absenzen"] + 24, "Feiertage", "xs", "var(--d-sub,#5b616b)", "middle")
    # today
    xt = X("14.12.2026") + k / 2
    d.add(f'<line x1="{xt:.1f}" y1="{top + 14}" x2="{xt:.1f}" y2="{bottom + 10}" stroke="var(--d-plum,#6a2c91)" '
          f'stroke-width="1.6" stroke-dasharray="4 4"/>')
    d.pill(xt, bottom + 22, "Stand 14.12.2026", "plum", "middle")
    return d


@diagram
def kalender(name):
    d = Diagram(name, 760, 330, "Geplante und tatsächliche Arbeitstage",
                "Kalender in Wochen vom 26.10.2026 bis 31.01.2027. Gelb gefüllt sind Tage mit Commits, "
                "gelb umrandet die geplanten Arbeitstage, grau die Ferien, violett die Besprechungen.")
    start = _d("26.10.2026")
    worked = {"07.11.2026", "08.11.2026", "09.11.2026", "11.11.2026", "12.11.2026", "13.11.2026", "14.11.2026",
              "11.12.2026", "12.12.2026", "13.12.2026", "14.12.2026"}
    planned = {"14.11.2026", "15.11.2026", "18.11.2026", "21.11.2026", "22.11.2026", "25.11.2026",
               "09.12.2026", "12.12.2026", "13.12.2026", "16.12.2026", "19.12.2026", "20.12.2026",
               "23.12.2026", "27.12.2026", "30.12.2026", "03.01.2027", "06.01.2027", "09.01.2027",
               "10.01.2027", "13.01.2027", "16.01.2027", "17.01.2027", "20.01.2027", "23.01.2027",
               "24.01.2027", "27.01.2027"}
    off = [("26.11.2026", "06.12.2026"), ("24.12.2026", "26.12.2026"), ("31.12.2026", "02.01.2027")]
    meet = {"16.11.2026", "22.01.2027"}
    worked, planned, meet = ({_d(x) for x in s_} for s_ in (worked, planned, meet))
    offdays = set()
    for a, b in off:
        t = _d(a)
        while t <= _d(b):
            offdays.add(t)
            t += _dt.timedelta(days=1)
    cell, gap = 28, 5
    gx, gy = 70, 72
    days = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
    for i, dn in enumerate(days):
        d.text(gx - 12, gy + i * (cell + gap) + cell / 2, dn, "xs", "var(--d-sub,#5b616b)", "end")
    weeks = 14
    # sprint bands
    bands = [("Sprint 1", "26.10.2026", "12.11.2026"), ("Sprint 2", "12.11.2026", "14.12.2026"),
             ("Sprint 3", "15.12.2026", "22.01.2027")]
    for lbl, a, b in bands:
        wa, wb = (_d(a) - start).days // 7, (_d(b) - start).days // 7
        xa, xb = gx + wa * (cell + gap) + 4, gx + wb * (cell + gap) + cell - 4
        d.add(f'<line x1="{xa:.1f}" y1="30" x2="{xb:.1f}" y2="30" stroke="var(--d-gold,#e3a400)" '
              f'stroke-width="4" stroke-linecap="round"/>')
        d.text((xa + xb) / 2, 18, lbl, "xs", "var(--d-gold-ink,#5c4200)", "middle", weight=700)
    last_month = None
    for w in range(weeks):
        for i in range(7):
            t = start + _dt.timedelta(days=w * 7 + i)
            x, y = gx + w * (cell + gap), gy + i * (cell + gap)
            if t.day <= 7 and i == 0 or (w == 0 and i == 0):
                pass
            if t.month != last_month and t.day <= 7:
                mon = {10: "Okt.", 11: "Nov.", 12: "Dez.", 1: "Jan."}[t.month]
                d.text(x, gy - 16, mon, "xs", "var(--d-sub,#5b616b)")
                last_month = t.month
            if t in worked:
                fill, stroke, sw = "var(--d-gold,#e3a400)", "var(--d-gold,#e3a400)", 1
            elif t in offdays:
                fill, stroke, sw = "var(--d-line,#d9d5cb)", "var(--d-line,#d9d5cb)", 1
            else:
                fill, stroke, sw = "var(--d-zone,#f6f4ef)", "var(--d-line,#d9d5cb)", 1
            if t in planned:
                stroke, sw = "var(--d-gold,#e3a400)", 2.2
            d.add(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="6" fill="{fill}" stroke="{stroke}" '
                  f'stroke-width="{sw}"><title>{t.strftime("%d.%m.%Y")}</title></rect>')
            if t in meet:
                d.circle(x + cell / 2, y + cell / 2, 6, "plum", 2)
            if t == _d("14.12.2026"):
                d.add(f'<rect x="{x - 3}" y="{y - 3}" width="{cell + 6}" height="{cell + 6}" rx="8" fill="none" '
                      f'stroke="var(--d-plum,#6a2c91)" stroke-width="2"/>')
    # legend
    lx, ly = 560, 82
    items = [("var(--d-gold,#e3a400)", "var(--d-gold,#e3a400)", 1, "gearbeitet (Commits)"),
             ("var(--d-zone,#f6f4ef)", "var(--d-gold,#e3a400)", 2.2, "geplanter Arbeitstag"),
             ("var(--d-line,#d9d5cb)", "var(--d-line,#d9d5cb)", 1, "Ferien, Feiertage")]
    for i, (f, st, sw, lbl) in enumerate(items):
        y = ly + i * 34
        d.add(f'<rect x="{lx}" y="{y}" width="22" height="22" rx="5" fill="{f}" stroke="{st}" stroke-width="{sw}"/>')
        d.text(lx + 32, y + 11, lbl, "s", "var(--d-ink,#1f2328)")
    d.circle(lx + 11, ly + 3 * 34 + 11, 6, "plum", 2)
    d.text(lx + 32, ly + 3 * 34 + 11, "Besprechung", "s", "var(--d-ink,#1f2328)")
    d.add(f'<rect x="{lx - 2}" y="{ly + 4 * 34 - 2}" width="26" height="26" rx="7" fill="none" '
          f'stroke="var(--d-plum,#6a2c91)" stroke-width="2"/>')
    d.text(lx + 32, ly + 4 * 34 + 11, "heute, 14.12.2026", "s", "var(--d-ink,#1f2328)")
    return d


# --- charts ------------------------------------------------------------------------

SPRINTS = {"Sprint 1": (25, 25), "Sprint 2": (60, 59)}
BURN = [("01.11.2026", 0), ("08.11.2026", 9), ("15.11.2026", 30), ("10.12.2026", 30), ("13.12.2026", 67),
        ("14.12.2026", 84)]
SCOPE = [("01.11.2026", 77), ("14.12.2026", 77), ("14.12.2026", 85)]


@diagram
def velocity(name):
    d = Diagram(name, 760, 290, "Story Points pro Sprint",
                "Balken pro Sprint: geplant und erledigt. Sprint 1: 25 geplant, 25 erledigt. "
                f"Sprint 2: {SPRINTS['Sprint 2'][0]} geplant, {SPRINTS['Sprint 2'][1]} erledigt (Stand 14.12.2026).")
    x0, y0, y1, vmax = 70, 250, 50, 70
    k = (y0 - y1) / vmax
    for v in range(0, vmax + 1, 10):
        y = y0 - v * k
        d.add(f'<line x1="{x0}" y1="{y:.1f}" x2="740" y2="{y:.1f}" class="grid"/>')
        d.text(x0 - 10, y, str(v), "xs", "var(--d-sub,#5b616b)", "end")
    bw = 90
    for i, (lbl, (plan, done)) in enumerate(SPRINTS.items()):
        cx = 220 + i * 300
        for j, (v, role) in enumerate(((plan, "zone"), (done, "gold"))):
            x = cx - bw - 6 + j * (bw + 12)
            fill = "var(--d-line,#d9d5cb)" if role == "zone" else "var(--d-gold,#e3a400)"
            d.add(f'<rect x="{x}" y="{y0 - v * k:.1f}" width="{bw}" height="{v * k:.1f}" rx="6" fill="{fill}"/>')
            d.text(x + bw / 2, y0 - v * k - 14, str(v), "t", None, "middle")
        d.text(cx, y0 + 20, lbl, "t", None, "middle")
    d.add('<rect x="560" y="8" width="16" height="16" rx="4" fill="var(--d-line,#d9d5cb)"/>')
    d.text(584, 16, "geplant", "s")
    d.add('<rect x="650" y="8" width="16" height="16" rx="4" fill="var(--d-gold,#e3a400)"/>')
    d.text(674, 16, "erledigt", "s")
    return d


@diagram
def burnup(name):
    d = Diagram(name, 760, 300, "Burn-up über Sprint 1 und 2",
                "Erledigte Story Points über die Zeit (gelb) und Umfang (violett). Vom 15.11. bis 10.12. "
                "bleibt die Kurve flach, weil ich in dieser Zeit nicht am Projekt gearbeitet habe.")
    t0, t1 = _d("01.11.2026"), _d("14.12.2026")
    x0, x1, y0, y1, vmax = 70, 650, 255, 30, 90
    kx, ky = (x1 - x0) / (t1 - t0).days, (y0 - y1) / vmax

    def P(ds, v):
        return x0 + (_d(ds) - t0).days * kx, y0 - v * ky

    xa, _ = P("15.11.2026", 0)
    xb, _ = P("10.12.2026", 0)
    d.add(f'<rect x="{xa:.1f}" y="{y1}" width="{xb - xa:.1f}" height="{y0 - y1}" fill="var(--d-zone,#f6f4ef)"/>')
    d.text((xa + xb) / 2, y1 + 22, "Pause 15.11. bis 10.12.", "s", "var(--d-sub,#5b616b)", "middle")
    for v in range(0, vmax + 1, 15):
        y = y0 - v * ky
        d.add(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1 + 10}" y2="{y:.1f}" class="grid"/>')
        d.text(x0 - 10, y, str(v), "xs", "var(--d-sub,#5b616b)", "end")
    for ds in ("01.11.2026", "15.11.2026", "01.12.2026", "14.12.2026"):
        x, _ = P(ds, 0)
        d.text(x, y0 + 18, ds[:6], "xs", "var(--d-sub,#5b616b)", "middle")
    pts = [P(a, v) for a, v in BURN]
    area = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f" L{pts[-1][0]:.1f} {y0} L{pts[0][0]:.1f} {y0} Z"
    d.add(f'<path d="{area}" fill="var(--d-gold-soft,#fdf3d6)" stroke="none"/>')
    d.add('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) +
          '" fill="none" stroke="var(--d-gold,#e3a400)" stroke-width="3" stroke-linejoin="round"/>')
    for x, y in pts:
        d.circle(x, y, 4, "gold", 2)
    sp = [P(a, v) for a, v in SCOPE]
    d.add('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in sp) +
          '" fill="none" stroke="var(--d-plum,#6a2c91)" stroke-width="2.4" stroke-dasharray="7 5"/>')
    lx, ly = pts[-1]
    d.text(lx + 14, ly + 14, f"{BURN[-1][1]} erledigt", "t", "var(--d-gold-ink,#5c4200)")
    d.text(sp[-1][0] + 14, sp[-1][1] - 12, f"Umfang {SCOPE[-1][1]}", "t", "var(--d-plum,#6a2c91)")
    return d


@diagram
def kommunikation(name):
    ev = [("21.10.2026", "Kubernetes-Vorgabe", "Ausnahme für diese Arbeit", "card"),
          ("07.11.2026", "Feedback zum Einreichungsformular", "Formular überarbeitet, Version 2 gesendet", "card"),
          ("08.11.2026", "Zwischenstand mit Links", "an alle Experten gepostet", "card"),
          ("09.11.2026", "Formular freigegeben", "ohne Auflagen, Thanam Pangri betreut fachlich", "card"),
          ("12.11.2026", "Sprint 1 Review gepostet", "Doku zur Durchsicht vor Besprechung 1", "card"),
          ("16.11.2026", "Besprechung 1", "Doku gut, mehr visuell darstellen, Umsetzung mit dem Fachexperten anschauen", "plum"),
          ("14.12.2026", "Sprint 2 Review gepostet", "mit Protokoll Besprechung 1 und Vorbereitung Besprechung 2", "card"),
          ("offen", "Besprechung 2", "am 14.12. für diese Woche angefragt", "plum")]
    rh = 50
    d = Diagram(name, 760, 30 + len(ev) * rh, "Abstimmungen mit den Experten",
                "Zeitleiste der Abstimmungen vom 21.10. bis 14.12.2026: Teams-Posts und Mails in Weiss, "
                "Besprechungen in Violett.")
    lx = 120
    d.add(f'<line x1="{lx}" y1="20" x2="{lx}" y2="{20 + len(ev) * rh - 20}" stroke="var(--d-line,#d9d5cb)" stroke-width="3"/>')
    for i, (dt_, t, s_, role) in enumerate(ev):
        y = 20 + i * rh + 14
        d.text(lx - 18, y + 2, dt_[:6], "t", "var(--d-sub,#5b616b)", "end")
        d.circle(lx, y + 2, 8, "plum" if role == "plum" else "gold", 2.5)
        d.node(lx + 24, y - 18, 610, 42, t, None, role=role, sw=1.6 if role == "plum" else 1.2,
               dash=dt_ == "offen")
        tw = 14 + len(t) * 8.1
        d.text(lx + 24 + 14 + tw, y + 3, s_, "s", "var(--d-sub,#5b616b)" if role == "card" else "var(--d-plum-sub,#6a3d85)")
    return d


@diagram
def risiko_matrix(name):
    d = Diagram(name, 760, 400, "Risiko-Matrix",
                "Drei mal drei Felder nach Wahrscheinlichkeit und Auswirkung. Rot hohe Priorität, gelb "
                "beobachten, grün gering. R-S01 und R-T03 sind eingetreten.")
    gx, gy, cw, ch = 150, 36, 196, 96
    score_role = {1: "ok", 2: "ok", 3: "gold", 4: "gold", 6: "bad", 9: "bad"}
    cells = {(3, 1): ["R-E01"], (3, 2): ["R-T02", "R-K01", "R-S02"], (3, 3): ["R-S01"],
             (2, 1): ["R-E02", "R-E03"], (2, 2): ["R-T03", "R-P01"], (2, 3): ["R-T01"]}
    happened = {"R-S01", "R-T03"}
    for r, imp in enumerate((3, 2, 1)):
        for c, prob in enumerate((1, 2, 3)):
            x, y = gx + c * (cw + 6), gy + r * (ch + 6)
            d.rect(x, y, cw, ch, score_role[imp * prob], r=10, sw=1)
            d.text(x + cw - 10, y + 14, f"Score {imp * prob}", "xs", "var(--d-sub,#5b616b)", "end")
            ids = cells.get((imp, prob), [])
            px, py = x + 12, y + 40
            for rid in ids:
                lbl = rid + (" eingetreten" if rid in happened else "")
                from kit import text_width as _tw
                pw = _tw(lbl, 11.5, True) + 16
                if px + pw > x + cw - 8:
                    px, py = x + 12, py + 30
                d.pill(px, py, lbl, "plum" if rid in happened else "card", solid=rid in happened)
                px += pw + 8
    for r, lbl in enumerate(("hoch", "mittel", "niedrig")):
        d.text(gx - 14, gy + r * (ch + 6) + ch / 2, lbl, "t", None, "end")
    for c, lbl in enumerate(("niedrig", "mittel", "hoch")):
        d.text(gx + c * (cw + 6) + cw / 2, gy + 3 * (ch + 6) + 10, lbl, "t", None, "middle")
    d.text(gx - 14, 14, "AUSWIRKUNG", "h", "var(--d-sub,#5b616b)", "end")
    d.text(gx + 1.5 * (cw + 6), gy + 3 * (ch + 6) + 34, "WAHRSCHEINLICHKEIT", "h", "var(--d-sub,#5b616b)", "middle")
    return d


# --- Teil B: Theorie --------------------------------------------------------------

@diagram
def cicd_begriffe(name):
    d = Diagram(name, 760, 250, "Continuous Integration, Delivery und Deployment",
                "Drei Stufen. Continuous Integration baut und testet jede Änderung. Continuous Delivery "
                "bringt sie zusätzlich in eine Testumgebung, das Release braucht eine Freigabe. Continuous "
                "Deployment geht ohne Freigabe bis in Produktion. RDG nutzt Continuous Delivery.")
    cols = ["Änderung", "Build und Test", "Testumgebung", "Freigabe", "Release"]
    x0, cw, gap = 210, 98, 8
    for i, c in enumerate(cols):
        d.text(x0 + i * (cw + gap) + cw / 2, 20, c, "xs", "var(--d-sub,#5b616b)", "middle", weight=700)
    rows = [("Continuous Integration", 2, None), ("Continuous Delivery", 5, 3), ("Continuous Deployment", 5, -1)]
    for r, (lbl, n, manual) in enumerate(rows):
        y = 44 + r * 64
        rdg = r == 1
        d.rect(16, y - 6, 728, 56, "gold" if rdg else "ghost", r=12, sw=2 if rdg else 1)
        d.text(30, y + 22, lbl, "t", "var(--d-gold-ink,#5c4200)" if rdg else None)
        for i in range(n):
            x = x0 + i * (cw + gap)
            if i == manual:
                d.rect(x, y + 2, cw, 40, "plum", r=8, sw=2)
                d.text(x + cw / 2, y + 22, "ich gebe frei", "s", "var(--d-plum-ink,#3f1a57)", "middle", weight=700)
            else:
                d.rect(x, y + 2, cw, 40, "card", r=8, sw=1)
                lbl = "ohne Freigabe" if (manual == -1 and i == 3) else "automatisch"
                d.text(x + cw / 2, y + 22, lbl, "s", "var(--d-sub,#5b616b)", "middle")
    d.pill(x0 - 30, 44 + 64 + 2, "RDG", "gold", "middle", solid=True)
    return d


@diagram
def github_flow(name):
    d = Diagram(name, 760, 230, "GitHub Flow mit Conventional Commits und SemVer",
                "main ist eine durchgehende Linie. Für eine Änderung entsteht ein kurzer Branch mit Commits, "
                "dann ein Pull Request mit grüner CI und ein Merge zurück auf main. Ein Tag v0.1.0 markiert ein Release.")
    ym, yb = 140, 64
    d.add(f'<line x1="20" y1="{ym}" x2="740" y2="{ym}" stroke="var(--d-ink,#1f2328)" stroke-width="3" stroke-linecap="round"/>')
    d.text(24, ym + 26, "main, immer lauffähig", "t")
    for x in (60, 150, 560, 680):
        d.circle(x, ym, 7, "card", 2.5)
    d.add(f'<path d="M150 {ym} C200 {ym} 200 {yb} 250 {yb} L470 {yb} C520 {yb} 520 {ym} 560 {ym}" fill="none" '
          f'stroke="var(--d-gold,#e3a400)" stroke-width="3"/>')
    for x, lbl in ((270, "feat(web): show version"), (390, "test(web): version")):
        d.circle(x, yb, 7, "gold", 2.5)
        d.text(x, yb - 22, lbl, "xs", "var(--d-gold-ink,#5c4200)", "middle", weight=600)
    d.text(256, yb + 24, "Branch feat/show-version", "s", "var(--d-sub,#5b616b)")
    d.pill(560, ym + 58, "Pull Request, CI grün, Squash-Merge", "ok", "middle", solid=True)
    d.add(f'<line x1="560" y1="{ym + 10}" x2="560" y2="{ym + 46}" stroke="var(--d-ok,#2f7a46)" stroke-width="1.5"/>')
    d.pill(680, ym - 30, "Tag v0.1.0", "plum", "middle", solid=True)
    d.text(680, ym + 26, "Release nach SemVer", "s", "var(--d-sub,#5b616b)", "middle")
    return d


# --- Teil B: Umsetzung ------------------------------------------------------------

@diagram
def oidc(name):
    d = Diagram(name, 760, 250, "Anmeldung der Pipeline per OIDC",
                "Fünf Schritte: Der Job fragt GitHub nach einem Token, GitHub stellt es für das Repository "
                "und die Umgebung test aus, Entra ID prüft es gegen die Vertrauensregel und gibt ein "
                "kurzlebiges Zugriffstoken, die Pipeline deployt nur in ihre Ressourcen.")
    steps = [("Job fragt nach", "Deploy-Job in der Umgebung test", "si-githubactions", "var(--d-ink,#1f2328)"),
             ("GitHub stellt aus", "Token für Repo rdg und Umgebung test", "si-github", "var(--d-ink,#1f2328)"),
             ("Entra ID prüft", "passt es zur Vertrauensregel?", "azure-azure-active-directory", None),
             ("Zugriff für Minuten", "Zugriffstoken nur für diese Identität", "md-shield-check-outline",
              "var(--d-plum,#6a2c91)"),
             ("Pipeline deployt", "nur RDG-Gruppe und State", "azure-resource-groups", None)]
    w, gap, y, h = 132, 20, 30, 132
    for i, (t, s_, ic, col) in enumerate(steps):
        x = 10 + i * (w + gap)
        d.node(x, y, w, h, t, s_, ic=ic, ic_color=col, align="center", role="plum" if i == 3 else "card")
        d.circle(x + 6, y + 6, 11, "gold")
        d.text(x + 6, y + 6.5, str(i + 1), "xs", "var(--d-gold-ink,#5c4200)", "middle", weight=700)
        if i < 4:
            d.line([(x + w + 2, y + h / 2), (x + w + gap - 4, y + h / 2)])
    d.rect(10, 186, 740, 50, "zone", r=10, sw=1)
    d.icon("md-shield-check-outline", 24, 198, 26, "var(--d-ok,#2f7a46)")
    d.text(60, 203, "Kein gespeichertes Passwort.", "t")
    d.text(60, 222, "Ein Lauf aus einem anderen Branch bekommt die Umgebung test nicht und damit kein Token (T-10).",
           "s", "var(--d-sub,#5b616b)")
    return d


@diagram
def deployment(name):
    d = Diagram(name, 760, 320, "Deployment und Release",
                "Ein Merge auf main und ein Tag vX.Y.Z nutzen denselben Weg: Paket einmal bauen, in die "
                "Testumgebung deployen, Smoke-Test. Nach einem Merge ist die Testumgebung aktuell, nach "
                "einem Tag folgt meine Freigabe und dann das Release. Will der Plan etwas ersetzen oder "
                "löschen, stoppt der Lauf vor dem Apply.")
    d.node(14, 40, 140, 70, "Merge auf main", "nach grüner CI", align="center")
    d.node(14, 194, 140, 70, "Tag vX.Y.Z", "ich will ein Release", align="center")
    y, h = 112, 76
    d.node(184, y, 112, h, "Paket bauen", "einmal, mit Prüfsumme", align="center")
    d.node(318, y, 150, h, "Deploy in Test", "Plan, Apply, Code, Web-App", align="center",
           ic=None)
    d.node(490, y, 112, h, "Smoke-Test", "läuft RDG?", align="center", role="ok")
    d.line([(154, 75), (168, 75), (168, 150), (180, 150)])
    d.line([(154, 229), (168, 229), (168, 150), (180, 150)])
    d.line([(296, 150), (314, 150)])
    d.line([(468, 150), (486, 150)])
    d.pill(393, y - 14, "OIDC", "plum", "middle")
    d.node(288, 238, 210, 70, "Stopp vor dem Apply", "wenn der Plan etwas ersetzen oder löschen will",
           role="bad", align="center")
    d.line([(393, y + h), (393, 234)], "bad dash")
    d.node(628, 30, 122, 70, "Test aktuell", "nach einem Merge", role="ok", align="center")
    d.node(628, 130, 122, 70, "Freigabe", "ich prüfe und gebe frei", role="plum", align="center", sw=2)
    d.node(628, 230, 122, 70, "Release", "genau dieses Paket", role="gold", align="center")
    d.line([(602, 140), (614, 140), (614, 65), (624, 65)], "ok")
    d.line([(602, 160), (624, 165)], "plum")
    d.line([(689, 200), (689, 226)], "gold")
    return d


@diagram
def erster_lauf(name):
    d = Diagram(name, 760, 230, "Erster Lauf des KI-Agenten am 13.12.2026",
                "42 Minuten vom Label bis in die Testumgebung: 3 Minuten arbeitet der Agent, 28 Minuten "
                "prüfe ich, 11 Minuten laufen CI und Deployment.")
    d.text(20, 34, "42", "big", "var(--d-ink,#1f2328)")
    d.text(62, 30, "Minuten vom Label bis in die Testumgebung", "t")
    d.text(62, 48, "Issue #34: die Settings-Seite soll die installierte Version zeigen", "s",
           "var(--d-sub,#5b616b)")
    x0, x1, y, h = 20, 740, 84, 46
    k = (x1 - x0) / 42
    segs = [(0, 3, "gold", "Agent", "3 Min."), (3, 31, "plum", "mein Review", "28 Min."),
            (31, 42, "ok", "CI und Deploy", "11 Min.")]
    for a, b, role, lbl, dur in segs:
        xa, xb = x0 + a * k, x0 + b * k
        d.rect(xa + 1, y, xb - xa - 2, h, role, r=8, sw=1.5)
        if xb - xa > 120:
            _, _, ink, _ = __import__("kit").ROLES[role]
            d.text(xa + 14, y + h / 2, f"{lbl}, {dur}", "t", ink, size=13)
    d.text(x0 + 1.5 * k, y + h + 18, "Agent, 3 Min.", "xs", "var(--d-gold-ink,#5c4200)", "start", weight=700)
    for t, m in (("14:10", 0), ("14:13", 3), ("14:41", 31), ("14:52", 42)):
        x = x0 + m * k
        d.add(f'<line x1="{x:.1f}" y1="{y - 8}" x2="{x:.1f}" y2="{y}" stroke="var(--d-sub,#5b616b)" stroke-width="1.5"/>')
        d.text(x, y - 16, t, "xs", "var(--d-sub,#5b616b)", "middle" if 0 < m < 42 else ("start" if m == 0 else "end"))
    stats = [("6 Dateien", "mit Tests, Doku nachgeführt"), ("51 Tests", "grün, wie im PR angegeben"),
             ("0 Regelverstösse", "keine verbotene Datei"), ("0.25 USD", "rechnerisch, läuft übers Abo")]
    sw_ = 171
    for i, (a, b) in enumerate(stats):
        x = 20 + i * (sw_ + 12)
        d.rect(x, 158, sw_, 58, "zone", r=10, sw=1)
        d.text(x + 14, 178, a, "t", None, size=16)
        d.text(x + 14, 199, b, "xs", "var(--d-sub,#5b616b)")
    return d


@diagram
def schleusen(name):
    d = Diagram(name, 760, 300, "Fünf Schleusen zwischen einem Issue und main",
                "Ein Issue muss fünf Schleusen passieren, bevor eine Änderung auf main kommt: Gate-Job, "
                "wenige Rechte, Regeln in CLAUDE.md, Ruleset auf main und mein Review. Unter jeder Schleuse "
                "steht, was sie stoppt und welcher Test es belegt.")
    gates = [("Gate-Job", "Issue und Label von mir?", "Agent startet nicht", "T-06"),
             ("Wenig Rechte", "kein Azure, 60 Runden, 45 Min.", "kein Zugriff möglich", "SEC-2"),
             ("CLAUDE.md", "ist die Änderung erlaubt?", "Kommentar statt Änderung", "T-08"),
             ("Ruleset", "nur PR mit 6 grünen Checks", "Push abgewiesen", "T-02"),
             ("Mein Review", "passt die Änderung?", "zurück oder geschlossen", "")]
    w, gap, y, h = 126, 20, 70, 100
    x0 = 20 + 10
    d.add(f'<line x1="14" y1="{y + h / 2}" x2="748" y2="{y + h / 2}" stroke="var(--d-gold,#e3a400)" '
          f'stroke-width="6" stroke-linecap="round" opacity=".55"/>')
    d.pill(14, 30, "Issue mit Label", "card")
    d.pill(746, 30, "Merge auf main", "ok", "end", solid=True)
    for i, (t, s_, stop, test) in enumerate(gates):
        x = x0 + i * (w + gap) + 6
        role = "plum" if i == 4 else "card"
        d.node(x, y, w, h, t, s_, role=role, align="center", sw=2 if i == 4 else 1.4)
        d.circle(x + 6, y + 6, 11, "gold")
        d.text(x + 6, y + 6.5, str(i + 1), "xs", "var(--d-gold-ink,#5c4200)", "middle", weight=700)
        d.line([(x + w / 2, y + h + 2), (x + w / 2, y + h + 24)], "bad dash")
        d.node(x, y + h + 28, w, 66, stop, test or "", role="bad", align="center", title_size=13)
    return d


# --- Projektseiten -----------------------------------------------------------------

@diagram
def board_flow(name):
    d = Diagram(name, 760, 200, "Ablauf einer Story im Board",
                "Fünf Spalten: Backlog, ToDo, In Progress, In Review und Done. Nach ToDo kommt eine Story "
                "erst mit erfüllter Definition of Ready, nach Done erst mit erfüllter Definition of Done "
                "und meinem OK. Aus dem Review kann sie zur Nacharbeit zurück.")
    cols = [("Backlog", "card"), ("ToDo", "card"), ("In Progress", "gold"), ("In Review", "card"), ("Done", "ok")]
    w, gap, y, h = 118, 34, 70, 56
    xs = [14 + i * (w + gap) for i in range(5)]
    for i, (t, role) in enumerate(cols):
        d.node(xs[i], y, w, h, t, None, role=role, align="center", sw=1.6 if role != "card" else 1.2)
    for i in range(4):
        d.line([(xs[i] + w, y + h / 2), (xs[i + 1] - 4, y + h / 2)])
    d.pill((xs[0] + w + xs[1]) / 2, y - 22, "Definition of Ready", "plum", "middle")
    d.pill((xs[3] + w + xs[4]) / 2, y - 22, "Definition of Done und mein OK", "plum", "middle")
    d.curve(f"M{xs[3] + w / 2:.1f} {y + h} C{xs[3] + w / 2:.1f} {y + h + 46} {xs[2] + w / 2:.1f} {y + h + 46} "
            f"{xs[2] + w / 2:.1f} {y + h + 4}", "bad dash")
    d.text((xs[2] + xs[3] + w) / 2, y + h + 50, "Nacharbeit", "xs", "var(--d-bad,#c8382f)", "middle", weight=600)
    return d


@diagram
def traceability(name):
    d = Diagram(name, 760, 372, "Vom Ziel über die Stories zum Nachweis",
                "Pro Ziel die Stories und die Nachweise. Grün ist erledigt oder bestanden, gestrichelt noch offen.")
    rows = [("Z1 Sauberes DevOps-Projekt", [("CI-1 bis CI-6", True)], [("T-01, T-02", True)]),
            ("Z2 Deployment und Freigabe", [("DEP-1 bis DEP-6", True), ("DEP-7", False)],
             [("T-03, T-04, T-05, T-09, T-10", True)]),
            ("Z3 KI-Wartung", [("AI-1, AI-9", True), ("AI-2 bis AI-5", False)],
             [("Durchstich", True), ("KI-Auswertung, 8 Test-Issues", False)]),
            ("Z4 KI eingeschränkt", [("SEC-1 bis SEC-3", True), ("SEC-4", False)],
             [("T-02, T-06, T-08", True), ("T-07 Prompt Injection", False)])]
    for lbl, x in (("ZIEL", 20), ("STORIES", 290), ("NACHWEIS", 500)):
        d.text(x, 16, lbl, "h", "var(--d-sub,#5b616b)")
    y = 34
    for goal, stories, proofs in rows:
        n = max(len(stories), len(proofs))
        hh = n * 40 - 8
        d.node(20, y, 240, hh, goal, None, role="gold", sw=1.6)
        for i in range(n):
            yy = y + i * 40
            if i < len(stories):
                t, ok = stories[i]
                d.node(290, yy, 180, 32, t, None, role="ok" if ok else "ghost", dash=not ok, title_size=13)
                d.line([(260, y + hh / 2), (275, y + hh / 2), (275, yy + 16), (286, yy + 16)], arrow=True)
            if i < len(proofs):
                t, ok = proofs[i]
                d.node(500, yy, 240, 32, t, None, role="ok" if ok else "ghost", dash=not ok, title_size=13)
                src = min(i, len(stories) - 1)
                d.line([(470, y + src * 40 + 16), (496, yy + 16)])
        y += hh + 18
    return d


def main(argv):
    OUT.mkdir(parents=True, exist_ok=True)
    names = argv or list(DIAGRAMS)
    for n in names:
        svg = DIAGRAMS[n](n).svg()
        (OUT / f"{n}.svg").write_text(svg, encoding="utf-8")
        print("wrote", n)


if __name__ == "__main__":
    main(sys.argv[1:])
