// Visuelle Elemente der Doku (Story DOC-6).
// Die Quelle bleibt Markdown (Liste oder Tabelle in einem <div class="rg-..." markdown>).
// Dieses Script macht daraus auf der Website einen Klick-Ablauf, Kacheln oder Balken.
// Ohne Script (Markdown-Export) bleibt der Inhalt vollständig lesbar, im PDF wird alles gedruckt.
(function () {
  "use strict";

  // Klick-Ablauf: <div class="rg-steps" markdown> mit einer nummerierten Liste.
  // Der fett gedruckte Anfang jedes Eintrags wird zum Knopf.
  function steps(box) {
    var list = box.querySelector("ol");
    if (!list || box.classList.contains("rg-js")) return;
    var items = Array.prototype.slice.call(list.children);
    if (!items.length) return;
    var nav = document.createElement("div");
    nav.className = "rg-nav";
    nav.setAttribute("role", "tablist");
    var current = 0;
    var buttons = items.map(function (li, i) {
      var strong = li.querySelector("strong");
      var b = document.createElement("button");
      b.type = "button";
      b.textContent = (i + 1) + " " + (strong ? strong.textContent.replace(/:$/, "") : "Schritt");
      b.addEventListener("click", function () { show(i); });
      nav.appendChild(b);
      return b;
    });
    var ctl = document.createElement("div");
    ctl.className = "rg-ctl";
    var prev = document.createElement("button");
    prev.type = "button";
    prev.textContent = "Zurück";
    var next = document.createElement("button");
    next.type = "button";
    next.textContent = "Weiter";
    var pos = document.createElement("span");
    ctl.appendChild(prev);
    ctl.appendChild(next);
    ctl.appendChild(pos);
    prev.addEventListener("click", function () { show(current - 1); });
    next.addEventListener("click", function () { show(current + 1); });
    function show(i) {
      current = (i + items.length) % items.length;
      items.forEach(function (li, k) { li.classList.toggle("rg-on", k === current); });
      buttons.forEach(function (b, k) {
        if (k === current) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current");
      });
      pos.textContent = "Station " + (current + 1) + " von " + items.length;
    }
    list.parentNode.insertBefore(nav, list);
    list.parentNode.insertBefore(ctl, list.nextSibling);
    box.classList.add("rg-js");
    show(0);
  }

  // Kacheln: <div class="rg-tiles" markdown> mit einer Tabelle (Spalten ID, Ziel, ..., Ergebnis).
  // Pro Ziel eine Gruppe, grün = bestanden, gestrichelt = offen. Klick springt zur Zeile.
  function tiles(box) {
    var table = box.querySelector("table");
    if (!table || box.querySelector(".rg-tilebox")) return;
    var head = Array.prototype.map.call(table.querySelectorAll("thead th"), function (th) { return th.textContent.trim(); });
    var goalCol = head.indexOf("Ziel");
    var resultCol = head.indexOf("Ergebnis");
    if (goalCol < 0 || resultCol < 0) return;
    var groups = {};
    var order = [];
    Array.prototype.forEach.call(table.querySelectorAll("tbody tr"), function (tr) {
      var cells = tr.children;
      var id = cells[0].textContent.trim();
      var goal = cells[goalCol].textContent.trim();
      var result = cells[resultCol].textContent.trim().toLowerCase();
      tr.id = tr.id || id.toLowerCase();
      if (!groups[goal]) { groups[goal] = []; order.push(goal); }
      groups[goal].push({ id: id, row: tr, ok: result.indexOf("bestanden") === 0 });
    });
    var wrap = document.createElement("div");
    wrap.className = "rg-tilebox";
    order.sort().forEach(function (goal) {
      var g = document.createElement("div");
      var h = document.createElement("h4");
      var done = groups[goal].filter(function (t) { return t.ok; }).length;
      h.textContent = goal + ": " + done + " von " + groups[goal].length + " bestanden";
      var row = document.createElement("div");
      row.className = "rg-row";
      groups[goal].forEach(function (t) {
        var a = document.createElement("a");
        a.href = "#" + t.row.id;
        a.textContent = t.id;
        a.title = t.ok ? "bestanden" : "offen";
        if (!t.ok) a.className = "rg-open";
        a.addEventListener("click", function () {
          t.row.classList.add("rg-flash");
          setTimeout(function () { t.row.classList.remove("rg-flash"); }, 1600);
        });
        row.appendChild(a);
      });
      g.appendChild(h);
      g.appendChild(row);
      wrap.appendChild(g);
    });
    var legend = document.createElement("div");
    legend.className = "rg-legend";
    legend.textContent = "Ausgefüllt: bestanden. Gestrichelt: noch offen. Ein Klick springt zur Zeile in der Tabelle.";
    wrap.appendChild(legend);
    box.insertBefore(wrap, box.firstChild);
  }

  // Fortschrittsbalken: <div class="rg-glance" data-done="48" data-total="52" markdown>
  function glance(box) {
    var done = parseFloat(box.getAttribute("data-done"));
    var total = parseFloat(box.getAttribute("data-total"));
    if (!(total > 0) || box.querySelector(".rg-bar")) return;
    var bar = document.createElement("div");
    bar.className = "rg-bar";
    bar.setAttribute("role", "img");
    bar.setAttribute("aria-label", done + " von " + total + " Story Points erledigt");
    var fill = document.createElement("span");
    fill.style.width = Math.min(100, Math.round(done / total * 100)) + "%";
    bar.appendChild(fill);
    box.appendChild(bar);
  }

  // Status-Chips: <div class="rg-chips" markdown> mit einer Tabelle, die eine Spalte "Status" hat.
  function chips(box) {
    Array.prototype.forEach.call(box.querySelectorAll("table"), function (table) {
      var head = Array.prototype.map.call(table.querySelectorAll("thead th"), function (th) { return th.textContent.trim(); });
      var col = head.indexOf("Status");
      if (col < 0) return;
      Array.prototype.forEach.call(table.querySelectorAll("tbody tr"), function (tr) {
        var cell = tr.children[col];
        if (!cell || cell.querySelector(".rg-chip")) return;
        var text = cell.textContent.trim();
        var low = text.toLowerCase();
        var kind = /gelöst|erledigt|erreicht|bestanden/.test(low) ? "rg-ok" : /arbeit|teilweise/.test(low) ? "rg-wip" : "rg-open";
        var span = document.createElement("span");
        span.className = "rg-chip " + kind;
        span.textContent = text;
        cell.textContent = "";
        cell.appendChild(span);
      });
    });
  }

  // Karten (Startseite): "Erreicht" und "Läuft:" am Anfang einer Zeile als farbiger Chip
  function cards(box) {
    Array.prototype.forEach.call(box.querySelectorAll("p > strong:first-child"), function (st) {
      if (st.classList.contains("rg-chip")) return;
      var t = st.textContent.trim();
      if (/^Erreicht/.test(t)) st.className = "rg-chip rg-ok";
      else if (/^Läuft/.test(t)) st.className = "rg-chip rg-wip";
      else return;
      st.textContent = t.replace(/:$/, "");
    });
  }

  function run() {
    document.querySelectorAll(".grid.cards").forEach(cards);
    document.querySelectorAll(".rg-steps").forEach(steps);
    document.querySelectorAll(".rg-tiles").forEach(tiles);
    document.querySelectorAll(".rg-glance").forEach(glance);
    document.querySelectorAll(".rg-chips").forEach(chips);
  }

  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(run);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else {
    run();
  }
})();
