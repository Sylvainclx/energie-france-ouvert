/* Tableau de bord energie-france-ouvert — rendu côté navigateur, sans bibliothèque externe. */
(function () {
  "use strict";

  var SVG_NS = "http://www.w3.org/2000/svg";
  var COLORS = {
    consommation: "#1c2430", nucleaire: "#c8860d", hydraulique: "#1f6fb2", eolien: "#2e8b74",
    solaire: "#d9a400", gaz: "#8a5a44", parc: "#c8860d", prodnuc: "#c8860d",
    phys: "#1f4e79", comm: "#7a4fa3", ext: "#1f4e79", ie: "#7a4fa3"
  };

  function $(id) { return document.getElementById(id); }
  function el(tag, attrs, text) {
    var e = document.createElementNS(SVG_NS, tag);
    if (attrs) { Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); }); }
    if (text !== undefined) { e.textContent = text; }
    return e;
  }
  function h(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined) { e.textContent = text; }
    return e;
  }
  function isNum(v) { return typeof v === "number" && isFinite(v); }

  var nfCache = {};
  function fmt(v, dec) {
    if (!isNum(v)) { return "—"; }
    dec = dec || 0;
    var key = String(dec);
    if (!nfCache[key]) {
      nfCache[key] = new Intl.NumberFormat("fr-FR", { minimumFractionDigits: dec, maximumFractionDigits: dec });
    }
    return nfCache[key].format(v);
  }
  function fmtDate(iso) {
    if (!iso) { return "—"; }
    var m = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso);
    return m ? m[3] + "/" + m[2] + "/" + m[1] : iso;
  }
  function fmtDateTimeParis(iso) {
    if (!iso) { return "—"; }
    var d = new Date(iso);
    if (isNaN(d.getTime())) { return iso; }
    return new Intl.DateTimeFormat("fr-FR", {
      timeZone: "Europe/Paris", day: "2-digit", month: "2-digit", year: "numeric",
      hour: "2-digit", minute: "2-digit"
    }).format(d).replace(",", "") + " (heure de Paris)";
  }
  function parisParts(iso) {
    var d = new Date(iso);
    var parts = new Intl.DateTimeFormat("fr-FR", {
      timeZone: "Europe/Paris", day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit", hour12: false
    }).formatToParts(d);
    var o = {};
    parts.forEach(function (p) { o[p.type] = p.value; });
    return o;
  }

  /* ---------- échelles ---------- */
  function niceTicks(min, max, count) {
    if (min === max) { max = min + 1; }
    var span = max - min;
    var raw = span / Math.max(1, count);
    var mag = Math.pow(10, Math.floor(Math.log10(raw)));
    var norm = raw / mag;
    var step = (norm < 1.5 ? 1 : norm < 3 ? 2 : norm < 7 ? 5 : 10) * mag;
    var start = Math.floor(min / step) * step;
    var end = Math.ceil(max / step) * step;
    var ticks = [];
    for (var v = start; v <= end + step * 1e-9; v += step) { ticks.push(Math.round(v * 1e6) / 1e6); }
    return { ticks: ticks, min: start, max: end };
  }

  function svgRoot(container, width, height, title) {
    container.innerHTML = "";
    var svg = el("svg", { viewBox: "0 0 " + width + " " + height, role: "img", "aria-label": title || "" });
    if (title) { svg.appendChild(el("title", {}, title)); }
    container.appendChild(svg);
    return svg;
  }

  function drawYAxis(svg, t, y, left, right, dec) {
    t.ticks.forEach(function (v) {
      var yy = y(v);
      svg.appendChild(el("line", { x1: left, x2: right, y1: yy, y2: yy, stroke: v === 0 ? "#9aa7b5" : "#e6e9ed", "stroke-width": 1 }));
      svg.appendChild(el("text", { x: left - 6, y: yy + 4, "text-anchor": "end", "font-size": 11, fill: "#56616f" }, fmt(v, dec)));
    });
  }

  /* Courbes : series = [{label, color, values:[{x, y}], dash}] ; x en millisecondes ou index numérique */
  function lineChart(container, series, opts) {
    opts = opts || {};
    var W = 900, H = 380, left = 64, right = W - 16, top = 14, bottom = H - 46;
    var svg = svgRoot(container, W, H, opts.title);
    var xs = [], ys = [];
    series.forEach(function (s) {
      s.values.forEach(function (p) { if (isNum(p.y)) { xs.push(p.x); ys.push(p.y); } });
    });
    if (!xs.length) { container.appendChild(h("p", "small", "Données indisponibles.")); return; }
    var xmin = Math.min.apply(null, xs), xmax = Math.max.apply(null, xs);
    var ymin = Math.min.apply(null, ys), ymax = Math.max.apply(null, ys);
    if (!opts.freeBaseline) { ymin = Math.min(0, ymin); ymax = Math.max(0, ymax); }
    var t = niceTicks(ymin, ymax, 6);
    function X(v) { return xmax === xmin ? left : left + (v - xmin) / (xmax - xmin) * (right - left); }
    function Y(v) { return bottom - (v - t.min) / (t.max - t.min) * (bottom - top); }
    drawYAxis(svg, t, Y, left, right, opts.yDecimals || 0);
    (opts.xTicks || []).forEach(function (tk) {
      var xx = X(tk.x);
      svg.appendChild(el("line", { x1: xx, x2: xx, y1: top, y2: bottom, stroke: "#eef0f3", "stroke-width": 1 }));
      svg.appendChild(el("text", { x: xx, y: bottom + 18, "text-anchor": "middle", "font-size": 11, fill: "#56616f" }, tk.label));
    });
    if (opts.yLabel) {
      svg.appendChild(el("text", { x: 14, y: (top + bottom) / 2, "font-size": 11, fill: "#56616f", transform: "rotate(-90 14 " + (top + bottom) / 2 + ")", "text-anchor": "middle" }, opts.yLabel));
    }
    series.forEach(function (s) {
      var d = "", pen = false;
      s.values.forEach(function (p) {
        if (!isNum(p.y)) { pen = false; return; }
        d += (pen ? " L " : " M ") + X(p.x).toFixed(1) + " " + Y(p.y).toFixed(1);
        pen = true;
      });
      var attrs = { d: d, fill: "none", stroke: s.color, "stroke-width": s.width || 1.8, "stroke-linejoin": "round" };
      if (s.dash) { attrs["stroke-dasharray"] = s.dash; }
      svg.appendChild(el("path", attrs));
    });
  }

  /* Barres verticales : items = [{label, value, muted}] */
  function barChart(container, items, opts) {
    opts = opts || {};
    var W = 900, H = 360, left = 70, right = W - 16, top = 14, bottom = H - 56;
    var svg = svgRoot(container, W, H, opts.title);
    var vals = items.map(function (i) { return i.value; }).filter(isNum);
    if (!vals.length) { container.appendChild(h("p", "small", "Données indisponibles.")); return; }
    var ymin = Math.min(0, Math.min.apply(null, vals)), ymax = Math.max(0, Math.max.apply(null, vals));
    var t = niceTicks(ymin, ymax, 5);
    function Y(v) { return bottom - (v - t.min) / (t.max - t.min) * (bottom - top); }
    drawYAxis(svg, t, Y, left, right, opts.yDecimals || 0);
    var n = items.length;
    var bw = (right - left) / n;
    var every = Math.ceil(n / (opts.maxLabels || 12));
    items.forEach(function (it, i) {
      if (isNum(it.value)) {
        var x = left + i * bw + bw * 0.15;
        var y0 = Y(0), y1 = Y(it.value);
        var rect = el("rect", {
          x: x.toFixed(1), y: Math.min(y0, y1).toFixed(1), width: (bw * 0.7).toFixed(1),
          height: Math.max(0.5, Math.abs(y1 - y0)).toFixed(1), fill: opts.color || "#1f4e79",
          opacity: it.muted ? 0.45 : 0.9
        });
        rect.appendChild(el("title", {}, it.label + " : " + fmt(it.value, opts.tipDecimals || 0) + (opts.unit ? " " + opts.unit : "")));
        svg.appendChild(rect);
      }
      if (i % every === 0) {
        var cx = left + i * bw + bw / 2;
        svg.appendChild(el("text", { x: cx, y: bottom + 16, "text-anchor": opts.rotateLabels ? "end" : "middle", "font-size": 11, fill: "#56616f",
          transform: opts.rotateLabels ? "rotate(-45 " + cx + " " + (bottom + 16) + ")" : "" }, it.label));
      }
    });
    if (opts.yLabel) {
      svg.appendChild(el("text", { x: 14, y: (top + bottom) / 2, "font-size": 11, fill: "#56616f", transform: "rotate(-90 14 " + (top + bottom) / 2 + ")", "text-anchor": "middle" }, opts.yLabel));
    }
  }

  /* Barres horizontales groupées : rows = [{label, values:[..]}], series = [{label, color}] */
  function groupedBarsH(container, rows, series, opts) {
    opts = opts || {};
    var W = 900, left = 64, right = W - 20, top = 10;
    var rowH = 12 * series.length + 12;
    var H = top + rows.length * rowH + 40;
    var svg = svgRoot(container, W, H, opts.title);
    var vals = [];
    rows.forEach(function (r) { r.values.forEach(function (v) { if (isNum(v)) { vals.push(v); } }); });
    if (!vals.length) { container.appendChild(h("p", "small", "Données indisponibles.")); return; }
    var t = niceTicks(0, Math.max.apply(null, vals), 5);
    function X(v) { return left + (v - t.min) / (t.max - t.min) * (right - left); }
    var bottom = top + rows.length * rowH;
    t.ticks.forEach(function (v) {
      var xx = X(v);
      svg.appendChild(el("line", { x1: xx, x2: xx, y1: top, y2: bottom, stroke: "#e6e9ed", "stroke-width": 1 }));
      svg.appendChild(el("text", { x: xx, y: bottom + 18, "text-anchor": "middle", "font-size": 11, fill: "#56616f" }, fmt(v, 0)));
    });
    rows.forEach(function (r, i) {
      var y0 = top + i * rowH + 6;
      svg.appendChild(el("text", { x: left - 8, y: y0 + (series.length * 12) / 2 + 4, "text-anchor": "end", "font-size": 12, fill: "#1c2430" }, r.label));
      series.forEach(function (s, j) {
        var v = r.values[j];
        if (!isNum(v)) { return; }
        var rect = el("rect", { x: X(0), y: y0 + j * 12, width: Math.max(0, X(v) - X(0)).toFixed(1), height: 10, fill: s.color, opacity: 0.9 });
        rect.appendChild(el("title", {}, r.label + " — " + s.label + " : " + fmt(v, 0) + " MW"));
        svg.appendChild(rect);
      });
    });
  }

  /* Bande min–max quotidienne */
  function bandChart(container, rows, opts) {
    opts = opts || {};
    var W = 900, H = 360, left = 70, right = W - 16, top = 14, bottom = H - 50;
    var svg = svgRoot(container, W, H, opts.title);
    var vals = [];
    rows.forEach(function (r) { if (isNum(r.min)) { vals.push(r.min); } if (isNum(r.max)) { vals.push(r.max); } });
    if (!vals.length) { container.appendChild(h("p", "small", "Données indisponibles.")); return; }
    var t = niceTicks(Math.min(0, Math.min.apply(null, vals)), Math.max(0, Math.max.apply(null, vals)), 6);
    var n = rows.length;
    function X(i) { return n === 1 ? left : left + i / (n - 1) * (right - left); }
    function Y(v) { return bottom - (v - t.min) / (t.max - t.min) * (bottom - top); }
    drawYAxis(svg, t, Y, left, right, 0);
    var up = [], down = [];
    rows.forEach(function (r, i) {
      if (isNum(r.max)) { up.push(X(i).toFixed(1) + " " + Y(r.max).toFixed(1)); }
      if (isNum(r.min)) { down.unshift(X(i).toFixed(1) + " " + Y(r.min).toFixed(1)); }
    });
    svg.appendChild(el("polygon", { points: up.concat(down).join(" "), fill: opts.color, opacity: 0.18 }));
    [["max", false], ["min", true]].forEach(function (k) {
      var d = "", pen = false;
      rows.forEach(function (r, i) {
        var v = r[k[0]];
        if (!isNum(v)) { pen = false; return; }
        d += (pen ? " L " : " M ") + X(i).toFixed(1) + " " + Y(v).toFixed(1);
        pen = true;
      });
      svg.appendChild(el("path", { d: d, fill: "none", stroke: opts.color, "stroke-width": 1.6 }));
    });
    var every = Math.ceil(n / 8);
    rows.forEach(function (r, i) {
      if (i % every === 0) {
        svg.appendChild(el("text", { x: X(i), y: bottom + 18, "text-anchor": "middle", "font-size": 11, fill: "#56616f" }, fmtDate(r.date).slice(0, 5)));
      }
      var hit = el("rect", { x: X(i) - (right - left) / Math.max(1, n) / 2, y: top, width: (right - left) / Math.max(1, n), height: bottom - top, fill: "transparent" });
      hit.appendChild(el("title", {}, fmtDate(r.date) + " — min " + fmt(r.min) + " MW, max " + fmt(r.max) + " MW"));
      svg.appendChild(hit);
    });
    if (opts.yLabel) {
      svg.appendChild(el("text", { x: 14, y: (top + bottom) / 2, "font-size": 11, fill: "#56616f", transform: "rotate(-90 14 " + (top + bottom) / 2 + ")", "text-anchor": "middle" }, opts.yLabel));
    }
  }

  function legend(id, items) {
    var box = $(id);
    box.innerHTML = "";
    items.forEach(function (it) {
      var s = h("span");
      s.style.color = it.color;
      var i = h("i", it.kind || "");
      if (it.dash) { i.style.borderTopStyle = "dashed"; }
      s.appendChild(i);
      var lab = h("span", "", it.label);
      lab.style.color = "#1c2430";
      s.appendChild(lab);
      box.appendChild(s);
    });
  }

  function metaBlock(id, lines) {
    var box = $(id);
    box.innerHTML = "";
    lines.forEach(function (l) {
      var p = h("p");
      if (typeof l === "string") { p.textContent = l; }
      else { l.forEach(function (part) { p.appendChild(part); }); }
      box.appendChild(p);
    });
  }
  function link(href, text) {
    var a = h("a", "", text);
    a.href = href;
    a.rel = "noopener";
    return a;
  }
  function sourceLine(ds, snap) {
    return [
      document.createTextNode("Source : RTE, jeu ODRE "),
      link(ds.dataset_page || "#", ds.dataset_id),
      document.createTextNode(" — " + (ds.license || "licence non renseignée") + " — données récupérées le " + snap.generated_at_paris_label + ".")
    ];
  }

  function kpiCard(label, value, unit, detail, tagText, tagCls) {
    var c = h("div", "kpi");
    var l = h("p", "label", label);
    if (tagText) { l.appendChild(document.createTextNode(" ")); l.appendChild(h("span", "tag " + (tagCls || ""), tagText)); }
    c.appendChild(l);
    var v = h("p", "value", value);
    if (unit) { v.appendChild(h("small", "", " " + unit)); }
    c.appendChild(v);
    if (detail) { c.appendChild(h("p", "detail", detail)); }
    return c;
  }

  function sensLabel(solde, sens) {
    if (!isNum(solde)) { return "—"; }
    if (sens === "exportateur") { return "export net " + fmt(Math.abs(solde)) + " MW"; }
    if (sens === "importateur") { return "import net " + fmt(Math.abs(solde)) + " MW"; }
    return "solde nul";
  }

  function render(snap) {
    var D = snap.datasets || {};
    var K = snap.kpis || {};
    var tr = D["eco2mix-national-tr"] || {};
    var cd = D["eco2mix-national-cons-def"] || {};
    var pn = D["production-nette-nucleaire"] || {};
    var parc = D["parc-prod-par-filiere"] || {};
    var ie = D["imports-exports-commerciaux"] || {};
    var ex = D["extremas-quotidiens-flux-commerciaux"] || {};

    /* Bandeau */
    var sb = $("statusbar").querySelector(".wrap");
    sb.innerHTML = "";
    var s1 = h("span", "", "Instantané généré le ");
    s1.appendChild(h("strong", "", snap.generated_at_paris_label));
    sb.appendChild(s1);
    if (K.dernier_point_temps_reel) {
      var s2 = h("span", "", "Dernier point temps réel : ");
      s2.appendChild(h("strong", "", K.dernier_point_temps_reel.libelle_paris));
      sb.appendChild(s2);
    }
    if (K.dernier_point_consolide) {
      var s3 = h("span", "", "Dernier point consolidé : ");
      s3.appendChild(h("strong", "", K.dernier_point_consolide.libelle_paris));
      sb.appendChild(s3);
    }

    /* Alertes */
    var alerts = $("alertes");
    Object.keys(D).forEach(function (k) {
      var ds = D[k];
      if (ds.status !== "ok") {
        alerts.appendChild(h("p", "notice", "Jeu " + k + " : " + (ds.avertissement || ds.erreur || ("état " + ds.status)) ));
      }
    });

    /* KPI */
    var kp = $("kpis");
    kp.innerHTML = "";
    var when = K.dernier_point_temps_reel ? K.dernier_point_temps_reel.libelle_paris : "";
    kp.appendChild(kpiCard("Consommation nationale", fmt(K.consommation_mw), "MW", when, "temps réel", "tr"));
    kp.appendChild(kpiCard("Production nucléaire", fmt(K.nucleaire_mw), "MW",
      isNum(K.nucleaire_part_production_pct) ? fmt(K.nucleaire_part_production_pct, 1) + " % de la production (somme des huit filières)" : "", "temps réel", "tr"));
    kp.appendChild(kpiCard("Intensité carbone", fmt(K.taux_co2_g_par_kwh), "gCO₂eq/kWh", "Estimation éCO2mix — " + when, "temps réel", "tr"));
    kp.appendChild(kpiCard("Solde des échanges physiques", isNum(K.ech_physiques_mw) ? fmt(K.ech_physiques_mw) : "—", "MW",
      sensLabel(K.ech_physiques_mw, K.ech_physiques_sens) + " — " + when, "temps réel", "tr"));
    kp.appendChild(kpiCard("Solde des échanges commerciaux", isNum(K.solde_commercial_mw) ? fmt(K.solde_commercial_mw) : "—", "MW",
      sensLabel(K.solde_commercial_mw, K.solde_commercial_sens) + " (somme des cinq frontières éCO2mix)", "temps réel", "tr"));
    kp.appendChild(kpiCard("Puissance nucléaire installée", fmt(K.parc_nucleaire_installe_mw), "MW",
      K.parc_nucleaire_annee ? "Au 31 décembre " + K.parc_nucleaire_annee + " (parc-prod-par-filiere)" : "", "annuel", "cons"));

    /* Mix 48 h */
    if (tr.series_48h && tr.series_48h.length) {
      var defs = [
        ["consommation", "Consommation", COLORS.consommation, "5 4"],
        ["nucleaire", "Nucléaire", COLORS.nucleaire],
        ["hydraulique", "Hydraulique", COLORS.hydraulique],
        ["eolien", "Éolien", COLORS.eolien],
        ["solaire", "Solaire", COLORS.solaire],
        ["gaz", "Gaz", COLORS.gaz]
      ];
      var series = defs.map(function (d) {
        return {
          label: d[1], color: d[2], dash: d[3], width: d[0] === "consommation" ? 2.2 : 1.8,
          values: tr.series_48h.map(function (r) { return { x: new Date(r.t_utc).getTime(), y: r[d[0]] }; })
        };
      });
      var t0 = new Date(tr.series_48h[0].t_utc).getTime();
      var t1 = new Date(tr.series_48h[tr.series_48h.length - 1].t_utc).getTime();
      var ticks = [];
      var step = 6 * 3600 * 1000;
      var first = Math.ceil(t0 / step) * step;
      for (var tt = first; tt <= t1; tt += step) {
        var pp = parisParts(new Date(tt).toISOString());
        ticks.push({ x: tt, label: pp.day + "/" + pp.month + " " + pp.hour + "h" });
      }
      lineChart($("chart-mix"), series, { title: "Mix électrique français, 48 heures, temps réel", xTicks: ticks, yLabel: "MW" });
      legend("mix-legend", defs.map(function (d) { return { label: d[1], color: d[2], dash: d[3] }; }));
      var f = tr.fenetre_48h || {};
      $("mix-sub").textContent = "Du " + fmtDateTimeParis(f.debut_paris) + " au " + fmtDateTimeParis(f.fin_paris) + " — " + tr.series_48h.length + " points au pas quart d'heure.";
      var lines = [
        "Statut : temps réel, données provisoires (télémesures complétées par des forfaits et estimations).",
        sourceLine(tr, snap)
      ];
      if (f.echanges_physiques) {
        var ep = f.echanges_physiques;
        lines.push("Sur cette fenêtre de 48 h, échanges physiques : " + ep.points_importateurs + " points importateurs sur " + ep.points +
          " ; pointe d'importation " + fmt(ep.pointe_importation_mw) + " MW ; pointe d'exportation " + fmt(ep.pointe_exportation_mw) + " MW.");
      }
      if (f.echanges_commerciaux) {
        var ec = f.echanges_commerciaux;
        lines.push("Sur cette fenêtre de 48 h, échanges commerciaux (somme des ech_comm_*) : " + ec.points_importateurs + " points importateurs sur " + ec.points +
          " ; pointe d'importation " + fmt(ec.pointe_importation_mw) + " MW ; pointe d'exportation " + fmt(ec.pointe_exportation_mw) + " MW.");
      }
      metaBlock("meta-mix", lines);
    } else {
      $("chart-mix").appendChild(h("p", "small", "Données temps réel indisponibles."));
    }

    /* Consolidé */
    if (cd.contexte_annuel && cd.contexte_annuel.length) {
      var tbl = h("table");
      var thead = h("thead");
      var hr = h("tr");
      ["Année", "Nature", "Période couverte", "Consommation (TWh)", "Production nucléaire (TWh)", "Solde physique net exportateur (TWh)",
        "Solde commercial net exportateur (TWh)", "Pas demi-heure physiques importateurs", "Pointe d'importation physique (MW)"].forEach(function (c, i) {
        hr.appendChild(h("th", i >= 3 ? "num" : "", c));
      });
      thead.appendChild(hr);
      tbl.appendChild(thead);
      var tb = h("tbody");
      cd.contexte_annuel.forEach(function (a) {
        var r = h("tr");
        var cells = [
          String(a.annee) + (a.periode_complete ? "" : " (partielle)"),
          (a.nature || []).join(", "),
          fmtDate(a.debut_paris) + " → " + fmtDate(a.fin_paris),
          fmt(a.consommation_twh, 2), fmt(a.production_nucleaire_twh, 2),
          fmt(a.solde_physique_net_exportateur_twh, 2), fmt(a.solde_commercial_net_exportateur_twh, 2),
          fmt(a.points_demi_heure_physiques_importateurs) + " / " + fmt(a.points_demi_heure_production),
          fmt(a.pointe_importation_physique_mw)
        ];
        cells.forEach(function (c, i) { r.appendChild(h("td", i >= 3 ? "num" : "", c)); });
        tb.appendChild(r);
      });
      tbl.appendChild(tb);
      $("consdef").appendChild(tbl);
      metaBlock("meta-consdef", [
        "Dernier point consolidé avec production : " + cd.latest_label_paris + " (" + (cd.latest_nature || "") + "). Énergies = somme des puissances demi-horaires × 0,5 h. Soldes nets exportateurs positifs = exportateur net.",
        "Les compteurs de pas importateurs portent sur les pas demi-heure de production ; ils décrivent la distribution du solde et ne mesurent pas une capacité disponible.",
        sourceLine(cd, snap)
      ]);
    }

    /* Production nucléaire mensuelle */
    if (pn.mensuel && pn.mensuel.length) {
      var items = pn.mensuel.map(function (m) {
        return { label: m.mois.slice(5, 7) + "/" + m.mois.slice(2, 4), value: m.production_gwh / 1000, muted: !m.complet };
      });
      barChart($("chart-prodnuc"), items, { title: "Production nucléaire nette mensuelle", color: COLORS.prodnuc, yDecimals: 0, unit: "TWh", tipDecimals: 2, yLabel: "TWh", rotateLabels: true, maxLabels: 18 });
      legend("prodnuc-legend", [{ label: "Mois complet", color: COLORS.prodnuc, kind: "bar" }, { label: "Mois incomplet", color: "#e0c58a", kind: "bar" }]);
      $("prodnuc-sub").textContent = pn.mensuel.length + " derniers mois, en TWh (somme des valeurs horaires en GWh ÷ 1 000). Dernier point horaire : " + pn.dernier_point_label_paris + ".";
      var ann = (pn.annuel || []).filter(function (a) { return a.complet; }).slice(-3).map(function (a) {
        return a.annee + " : " + fmt(a.production_twh, 2) + " TWh";
      }).join(" ; ");
      metaBlock("meta-prodnuc", [
        "Totaux annuels (années civiles de Paris) : " + ann + ".",
        "Convention débutante ; définition exacte de « nette » non vérifiée, pas de rapprochement avec éCO2mix.",
        sourceLine(pn, snap)
      ]);
    }

    /* Parc */
    if (parc.series && parc.series.length) {
      var sdef = [
        ["parc_nucleaire_mw", "Nucléaire", "#c8860d"],
        ["parc_hydraulique_mw", "Hydraulique", "#1f6fb2"],
        ["parc_eolien_mw", "Éolien", "#2e8b74"],
        ["parc_solaire_mw", "Solaire", "#d9a400"],
        ["parc_thermique_fossile_mw", "Thermique fossile", "#8a5a44"]
      ];
      var rows = parc.series.map(function (r) {
        return { label: String(r.annee), values: sdef.map(function (s) { return r[s[0]]; }) };
      });
      groupedBarsH($("chart-parc"), rows, sdef.map(function (s) { return { label: s[1], color: s[2] }; }), { title: "Parc installé par filière" });
      legend("parc-legend", sdef.map(function (s) { return { label: s[1], color: s[2], kind: "bar" }; }));
      var last = parc.derniere_annee;
      $("parc-sub").textContent = "De " + parc.series[0].annee + " à " + last.annee + ". Au 31 décembre " + last.annee + " : nucléaire " + fmt(last.parc_nucleaire_mw) + " MW.";
      metaBlock("meta-parc", [parc.definition ? parc.definition.charAt(0).toUpperCase() + parc.definition.slice(1) + "." : "", sourceLine(parc, snap)]);
    }

    /* Extremas */
    if (ex.series_recentes && ex.series_recentes.length) {
      bandChart($("chart-ext"), ex.series_recentes.map(function (r) { return { date: r.date, min: r.solde_min_mw, max: r.solde_max_mw }; }),
        { title: "Extrêmes quotidiens du solde commercial", color: COLORS.ext, yLabel: "MW" });
      legend("ext-legend", [{ label: "Plage entre minimum et maximum du jour", color: COLORS.ext, kind: "band" }, { label: "Minimum et maximum", color: COLORS.ext }]);
      var dj = ex.dernier_jour || {};
      metaBlock("meta-ext", [
        ex.series_recentes.length + " derniers jours disponibles, du " + fmtDate(ex.series_recentes[0].date) + " au " + fmtDate(ex.derniere_date) +
          ". Dernier jour : minimum " + fmt(dj.solde_min_mw) + " MW, maximum " + fmt(dj.solde_max_mw) + " MW.",
        ex.convention_signe || "",
        sourceLine(ex, snap)
      ]);
    }

    /* Imports exports */
    if (ie.quotidien_recent && ie.quotidien_recent.length) {
      barChart($("chart-ie"), ie.quotidien_recent.map(function (r) {
        return { label: fmtDate(r.date).slice(0, 5), value: r.solde_net_exportateur_mwh / 1000, muted: false };
      }), { title: "Solde commercial net journalier", color: COLORS.ie, yDecimals: 0, unit: "GWh", tipDecimals: 1, yLabel: "GWh / jour", rotateLabels: true, maxLabels: 15 });
      legend("ie-legend", [{ label: "Solde commercial net exportateur du jour (GWh)", color: COLORS.ie, kind: "bar" }]);
      var t2 = h("table");
      var th2 = h("tr");
      ["Année", "Solde commercial net exportateur (TWh)", "Jours"].forEach(function (c, i) { th2.appendChild(h("th", i ? "num" : "", c)); });
      var thead2 = h("thead"); thead2.appendChild(th2); t2.appendChild(thead2);
      var tb2 = h("tbody");
      (ie.annuel || []).slice(-8).forEach(function (a) {
        var r = h("tr");
        r.appendChild(h("td", "", String(a.annee)));
        r.appendChild(h("td", "num", fmt(a.solde_net_exportateur_twh, 2)));
        r.appendChild(h("td", "num", fmt(a.jours)));
        tb2.appendChild(r);
      });
      t2.appendChild(tb2);
      $("ie-annuel").appendChild(t2);
      metaBlock("meta-ie", [
        "Graphique : " + ie.quotidien_recent.length + " derniers jours du jeu, jusqu'au " + fmtDate(ie.derniere_date) + ". Ce jeu s'arrête au " + fmtDate(ie.derniere_date) + " ; il n'est pas temps réel.",
        ie.convention_signe || "",
        "Années à positions horaires dédoublées (deux lignes par heure) : " + (ie.annees_positions_dedoublees || []).join(", ") + " ; l'énergie horaire y est la moyenne des deux lignes.",
        sourceLine(ie, snap)
      ]);
    }

    /* Tableau des sources */
    var usage = {
      "eco2mix-national-tr": "Mix temps réel au quart d'heure, consommation, intensité carbone, échanges physiques et commerciaux",
      "eco2mix-national-cons-def": "Contexte consolidé et définitif, bilans annuels",
      "production-nette-nucleaire": "Production nucléaire nette horaire, agrégée par mois et par an",
      "parc-prod-par-filiere": "Parc installé annuel par filière",
      "imports-exports-commerciaux": "Imports et exports commerciaux horaires par frontière",
      "extremas-quotidiens-flux-commerciaux": "Minimum et maximum quotidiens du solde commercial"
    };
    var tbody = $("sources").querySelector("tbody");
    ["eco2mix-national-tr", "eco2mix-national-cons-def", "production-nette-nucleaire", "parc-prod-par-filiere",
      "imports-exports-commerciaux", "extremas-quotidiens-flux-commerciaux"].forEach(function (k) {
      var ds = D[k] || { dataset_id: k };
      var r = h("tr");
      var c1 = h("td");
      c1.appendChild(link(ds.dataset_page || ("https://odre.opendatasoft.com/explore/dataset/" + k + "/"), k));
      if (ds.title) { c1.appendChild(h("div", "small", ds.title)); }
      r.appendChild(c1);
      r.appendChild(h("td", "", usage[k]));
      r.appendChild(h("td", "", ds.license || "—"));
      r.appendChild(h("td", "", ds.status || "—"));
      r.appendChild(h("td", "num", fmt(ds.record_count)));
      tbody.appendChild(r);
    });
  }

  fetch("data/snapshot.json", { cache: "no-cache" })
    .then(function (resp) {
      if (!resp.ok) { throw new Error("HTTP " + resp.status); }
      return resp.json();
    })
    .then(render)
    .catch(function (err) {
      $("statusbar").querySelector(".wrap").textContent = "Les données n'ont pas pu être chargées (" + err.message + ").";
    });
})();
