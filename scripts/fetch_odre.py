#!/usr/bin/env python3
"""Collecte ODRE pour le tableau de bord « energie-france-ouvert ».

Bibliothèque standard uniquement (urllib, json, datetime, zoneinfo) : aucune
dépendance pip n'est nécessaire, y compris dans GitHub Actions.

Six jeux ODRE (RTE), tous sous Licence Ouverte v2.0 (Etalab), sans clé d'API :
  1. eco2mix-national-tr
  2. eco2mix-national-cons-def
  3. production-nette-nucleaire
  4. parc-prod-par-filiere
  5. imports-exports-commerciaux
  6. extremas-quotidiens-flux-commerciaux

Sortie : site/data/snapshot.json

Règles appliquées :
- La licence déclarée dans les métadonnées de chaque jeu est contrôlée à chaque
  exécution. Si elle n'est plus une Licence Ouverte, les données du jeu ne sont
  pas republiées (statut « licence_non_conforme »).
- Le schéma (colonnes attendues) est contrôlé. En cas d'échec réseau, de licence
  ou de schéma, la dernière version valide du jeu est conservée depuis le
  snapshot précédent, avec un avertissement daté (statut « conserve_precedent »).
- Aucun prix spot n'est collecté (voir la section méthodologie du site).
- Aucune valeur n'est inventée : tout chiffre vient des réponses ODRE ou d'un
  calcul arithmétique explicite sur ces réponses.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

API = "https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets"
EXPLORE = "https://odre.opendatasoft.com/explore/dataset"
PARIS = ZoneInfo("Europe/Paris")
UA = "energie-france-ouvert/0.1 (tableau de bord open data ; collecte ODRE 4 fois par jour)"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site", "data", "snapshot.json")

DATASETS = [
    "eco2mix-national-tr",
    "eco2mix-national-cons-def",
    "production-nette-nucleaire",
    "parc-prod-par-filiere",
    "imports-exports-commerciaux",
    "extremas-quotidiens-flux-commerciaux",
]

EXPECTED_FIELDS = {
    "eco2mix-national-tr": [
        "date_heure", "consommation", "nucleaire", "eolien", "solaire", "hydraulique",
        "gaz", "charbon", "fioul", "bioenergies", "taux_co2", "ech_physiques",
        "ech_comm_angleterre", "ech_comm_espagne", "ech_comm_italie",
        "ech_comm_suisse", "ech_comm_allemagne_belgique",
    ],
    "eco2mix-national-cons-def": [
        "date_heure", "nature", "consommation", "nucleaire", "eolien", "solaire",
        "hydraulique", "gaz", "charbon", "fioul", "bioenergies", "taux_co2",
        "ech_physiques", "ech_comm_angleterre", "ech_comm_espagne",
        "ech_comm_italie", "ech_comm_suisse", "ech_comm_allemagne_belgique",
    ],
    "production-nette-nucleaire": ["horodate", "production_nette"],
    "parc-prod-par-filiere": [
        "annee", "parc_nucleaire", "parc_thermique_fossile", "parc_hydraulique",
        "parc_solaire", "parc_eolien", "parc_bioenergie",
    ],
    "imports-exports-commerciaux": [
        "date", "position", "fr_gb", "gb_fr", "fr_ch", "ch_fr", "fr_it", "it_fr",
        "fr_es", "es_fr", "export_france", "import_france", "cwe_core_fr", "fr_cwe_core",
    ],
    "extremas-quotidiens-flux-commerciaux": ["date", "solde_min", "solde_max", "temperature_moy"],
}

FILIERES = ["nucleaire", "eolien", "solaire", "hydraulique", "gaz", "charbon", "fioul", "bioenergies"]
ECH_COMM = [
    "ech_comm_angleterre", "ech_comm_espagne", "ech_comm_italie",
    "ech_comm_suisse", "ech_comm_allemagne_belgique",
]
DIR_COLS = ["fr_gb", "gb_fr", "fr_ch", "ch_fr", "fr_it", "it_fr", "fr_es", "es_fr", "cwe_core_fr", "fr_cwe_core"]


class CollecteError(Exception):
    pass


def http_json(url, retries=3, timeout=120):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = ""
            try:
                body = exc.read().decode("utf-8", "replace")[:300]
            except Exception:
                pass
            last = f"HTTP {exc.code} {body}"
            if exc.code in (400, 401, 403, 404):
                break
        except Exception as exc:  # réseau, délai, JSON invalide
            last = f"{type(exc).__name__}: {exc}"
        time.sleep(2 * (attempt + 1))
    raise CollecteError(f"{url} -> {last}")


def records(ds, **params):
    url = f"{API}/{ds}/records?" + urllib.parse.urlencode(params)
    data = http_json(url)
    if "results" not in data:
        raise CollecteError(f"réponse sans 'results' pour {ds}")
    return data


def export_json(ds, **params):
    url = f"{API}/{ds}/exports/json?" + urllib.parse.urlencode(params)
    data = http_json(url, timeout=300)
    if not isinstance(data, list):
        raise CollecteError(f"export JSON inattendu pour {ds}")
    return data


def num(v):
    """Convertit une valeur ODRE en nombre ; None, '' et 'ND' deviennent None."""
    if v is None or v == "":
        return None
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return v
    s = str(v).strip().replace("\u00a0", "").replace(" ", "").replace(",", ".")
    try:
        f = float(s)
    except ValueError:
        return None
    return int(f) if f.is_integer() and "." not in s else f


def parse_dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def iso_utc(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def iso_paris(dt):
    return dt.astimezone(PARIS).isoformat(timespec="seconds")


def label_paris(dt):
    p = dt.astimezone(PARIS)
    return p.strftime("%d/%m/%Y %H:%M") + " (heure de Paris)"


def r1(x, n=1):
    return None if x is None else round(x, n)


def metadata(ds):
    meta = http_json(f"{API}/{ds}")
    default = (meta.get("metas") or {}).get("default") or {}
    fields = [f.get("name") for f in meta.get("fields") or []]
    missing = [f for f in EXPECTED_FIELDS[ds] if f not in fields]
    return {
        "title": default.get("title"),
        "publisher": default.get("publisher"),
        "license": default.get("license"),
        "license_url": default.get("license_url"),
        "metadata_modified_utc": default.get("modified"),
        "data_processed_utc": default.get("data_processed"),
        "dataset_records_count": default.get("records_count"),
        "fields": fields,
        "missing_fields": missing,
    }


def licence_ok(licence):
    return bool(licence) and "licence ouverte" in licence.lower()


def local_dt(x):
    """Heure locale construite à partir des champs texte date + heure."""
    return datetime.fromisoformat(f"{x['date']}T{x['heure']}")


def local_key(x):
    try:
        return (local_dt(x), x.get("date_heure") or "")
    except Exception:
        return (parse_dt(x["date_heure"]).astimezone(PARIS).replace(tzinfo=None), x.get("date_heure") or "")


def base_entry(ds, meta):
    return {
        "dataset_id": ds,
        "title": meta["title"],
        "publisher": meta["publisher"],
        "license": meta["license"],
        "license_url": meta["license_url"],
        "source_url": f"{API}/{ds}/records",
        "dataset_page": f"{EXPLORE}/{ds}/",
        "metadata_modified_utc": meta["metadata_modified_utc"],
        "data_processed_utc": meta["data_processed_utc"],
        "dataset_records_count": meta["dataset_records_count"],
    }


# ---------------------------------------------------------------- éCO2mix TR

def mix_row(x):
    dt = parse_dt(x["date_heure"])
    row = {
        "t_utc": iso_utc(dt),
        "t_paris": iso_paris(dt),
        "date_paris": x.get("date"),
        "heure_paris": x.get("heure"),
    }
    for f in ["consommation"] + FILIERES + ["pompage", "taux_co2", "ech_physiques"] + ECH_COMM:
        row[f] = num(x.get(f))
    comm = [row[c] for c in ECH_COMM]
    row["solde_commercial_mw"] = None if any(v is None for v in comm) else sum(comm)
    prod = [row[f] for f in FILIERES]
    row["production_totale_mw"] = None if any(v is None for v in prod) else sum(prod)
    return row


def sens(solde):
    """Convention éCO2mix : négatif = exportateur, positif = importateur."""
    if solde is None:
        return None
    if solde < 0:
        return "exportateur"
    if solde > 0:
        return "importateur"
    return "nul"


def collect_tr(meta):
    ds = "eco2mix-national-tr"
    latest = records(ds, limit=1, where="consommation is not null", order_by="date_heure desc")
    if not latest["results"]:
        raise CollecteError("aucun point temps réel avec consommation")
    last = latest["results"][0]
    t_last = parse_dt(last["date_heure"])
    t_start = t_last - timedelta(hours=48)
    rows = export_json(
        ds,
        where=f"date_heure >= '{iso_utc(t_start)}' and date_heure <= '{iso_utc(t_last)}' and consommation is not null",
        order_by="date_heure",
    )
    rows = sorted(rows, key=lambda x: x["date_heure"])
    series = [mix_row(x) for x in rows]
    lr = mix_row(last)
    prod = lr["production_totale_mw"]
    part = None if not prod or lr["nucleaire"] is None else round(100.0 * lr["nucleaire"] / prod, 1)

    # Fenêtre glissante de 48 h : soldes et contre-indicateurs descriptifs.
    def window_stats(key):
        vals = [r[key] for r in series if r[key] is not None]
        if not vals:
            return None
        importing = [v for v in vals if v > 0]
        return {
            "pas_de_temps": "quart d'heure",
            "points": len(vals),
            "points_importateurs": len(importing),
            "part_points_importateurs_pct": round(100.0 * len(importing) / len(vals), 1),
            "pointe_importation_mw": max(importing) if importing else 0,
            "pointe_exportation_mw": -min(vals) if min(vals) < 0 else 0,
            "solde_net_exportateur_mwh": round(-sum(vals) * 0.25, 1),
        }

    entry = base_entry(ds, meta)
    entry.update({
        "status": "ok",
        "record_count": len(series),
        "records_with_consumption": latest.get("total_count"),
        "statut_donnees": "temps réel (télémesures complétées par des forfaits et estimations ; données provisoires)",
        "latest": lr,
        "latest_label_paris": label_paris(t_last),
        "nucleaire_part_production_pct": part,
        "series_48h": series,
        "fenetre_48h": {
            "debut_paris": iso_paris(t_start),
            "fin_paris": iso_paris(t_last),
            "echanges_physiques": window_stats("ech_physiques"),
            "echanges_commerciaux": window_stats("solde_commercial_mw"),
        },
        "notes": [
            "Les lignes postérieures au dernier point mesuré contiennent seulement des prévisions (J-1) : elles sont exclues par le filtre « consommation is not null ».",
            "Solde des échanges : négatif = France exportatrice, positif = France importatrice (description des champs ODRE).",
            "Part du nucléaire = nucleaire / somme des huit filières (nucleaire, eolien, solaire, hydraulique, gaz, charbon, fioul, bioenergies).",
        ],
    })
    return entry


# ------------------------------------------------------- éCO2mix cons-def

def collect_cons_def(meta):
    ds = "eco2mix-national-cons-def"
    latest = records(ds, limit=1, where="nucleaire is not null", order_by="date_heure desc")
    if not latest["results"]:
        raise CollecteError("aucun point consolidé avec production")
    last = latest["results"][0]
    t_last = parse_dt(last["date_heure"])
    natures = records(
        ds,
        select="nature, count(*) as n, min(date_heure) as debut, max(date_heure) as fin",
        group_by="nature",
        limit=10,
    )["results"]
    couv = []
    for n in natures:
        couv.append({
            "nature": n.get("nature"),
            "lignes": n.get("n"),
            "debut_paris": iso_paris(parse_dt(n["debut"])) if n.get("debut") else None,
            "fin_paris": iso_paris(parse_dt(n["fin"])) if n.get("fin") else None,
        })
    couv.sort(key=lambda c: c["debut_paris"] or "")

    # Contexte annuel : années civiles de Paris entièrement couvertes par des
    # données définitives, plus l'année consolidée en cours si présente.
    definitives = [c for c in couv if c["nature"] and "définitives" in c["nature"]]
    years = []
    if definitives:
        fin_def = parse_dt(definitives[-1]["fin_paris"])
        last_full = fin_def.astimezone(PARIS).year
        years = [last_full - 2, last_full - 1, last_full]
    consol = [c for c in couv if c["nature"] and "consolidées" in c["nature"]]
    if consol:
        y = parse_dt(consol[-1]["fin_paris"]).astimezone(PARIS).year
        if y not in years:
            years.append(y)

    annuels = []
    for y in years:
        start = datetime(y, 1, 1, tzinfo=PARIS)
        end = datetime(y + 1, 1, 1, tzinfo=PARIS)
        rows = export_json(
            ds,
            where=f"date_heure >= '{iso_utc(start)}' and date_heure < '{iso_utc(end)}'",
            select="date_heure,date,heure,nature,consommation,nucleaire,ech_physiques," + ",".join(ECH_COMM),
            order_by="date_heure",
        )
        # Tri par heure locale (champs date + heure) : le jour du passage à
        # l'heure d'été, quatre horodatages UTC sont dupliqués dans la source.
        rows.sort(key=local_key)
        if not rows:
            continue
        half = [x for x in rows if num(x.get("consommation")) is not None]
        natures_y = sorted({x.get("nature") for x in rows if x.get("nature")})
        conso = sum(num(x["consommation"]) for x in half)
        nuc = sum(num(x["nucleaire"]) for x in half if num(x.get("nucleaire")) is not None)
        phys_rows = [num(x["ech_physiques"]) for x in half if num(x.get("ech_physiques")) is not None]
        # Échanges commerciaux : pas de temps variable selon la période
        # (demi-heure jusqu'au 26/06/2024, quart d'heure ensuite, d'après la
        # présence des valeurs). Le pas est déduit de l'écart entre deux
        # lignes consécutives portant une valeur commerciale.
        comm = []
        for x in rows:
            vals = [num(x.get(c)) for c in ECH_COMM]
            if any(v is None for v in vals):
                continue
            comm.append((local_dt(x), sum(vals)))
        comm_mwh = 0.0
        steps = set()
        comm_imp = 0
        comm_peak_imp = 0
        for i, (t, v) in enumerate(comm):
            if i + 1 < len(comm):
                step = (comm[i + 1][0] - t).total_seconds() / 3600.0
            elif i > 0:
                step = (t - comm[i - 1][0]).total_seconds() / 3600.0
            else:
                step = 0.5
            if step <= 0 or step > 1:
                step = 0.25 if step > 1 else step
            steps.add(round(step, 2))
            comm_mwh += -v * step
            if v > 0:
                comm_imp += 1
                comm_peak_imp = max(comm_peak_imp, v)
        phys_imp = [v for v in phys_rows if v > 0]
        first_t = parse_dt(rows[0]["date_heure"]).astimezone(PARIS)
        last_t = parse_dt(rows[-1]["date_heure"]).astimezone(PARIS)
        complete = first_t <= start + timedelta(hours=1) and last_t >= end - timedelta(hours=1)
        annuels.append({
            "annee": y,
            "nature": natures_y,
            "periode_complete": complete,
            "debut_paris": first_t.isoformat(timespec="minutes"),
            "fin_paris": last_t.isoformat(timespec="minutes"),
            "points_demi_heure_production": len(half),
            "consommation_twh": round(conso * 0.5 / 1e6, 2),
            "production_nucleaire_twh": round(nuc * 0.5 / 1e6, 2),
            "solde_physique_net_exportateur_twh": round(-sum(phys_rows) * 0.5 / 1e6, 2),
            "points_demi_heure_physiques_importateurs": len(phys_imp),
            "pointe_importation_physique_mw": max(phys_imp) if phys_imp else 0,
            "solde_commercial_net_exportateur_twh": round(comm_mwh / 1e6, 2) if comm else None,
            "points_commerciaux": len(comm),
            "pas_commerciaux_heures": sorted(steps),
            "points_commerciaux_importateurs": comm_imp,
            "pointe_importation_commerciale_mw": comm_peak_imp if comm else None,
        })

    entry = base_entry(ds, meta)
    entry.update({
        "status": "ok",
        "record_count": records(ds, limit=0).get("total_count"),
        "record_count_note": "nombre de lignes du jeu ODRE ; le snapshot n'en conserve que le dernier point et les agrégats annuels",
        "statut_donnees": "consolidé ou définitif selon le champ « nature »",
        "latest": mix_row(last),
        "latest_nature": last.get("nature"),
        "latest_label_paris": label_paris(t_last),
        "couverture_par_nature": couv,
        "contexte_annuel": annuels,
        "notes": [
            "Production et consommation au pas demi-heure : énergie (MWh) = somme des puissances (MW) × 0,5 h.",
            "Échanges commerciaux : le pas de temps est déduit de l'écart entre lignes successives portant une valeur (0,5 h ou 0,25 h).",
            "Solde net exportateur (TWh) = − somme (solde × durée du pas) / 1 000 000 ; positif = exportateur net sur la période.",
            "Une année dont la nature est « Données consolidées » n'est pas définitive et peut être incomplète.",
        ],
    })
    return entry


# ------------------------------------------------ production-nette-nucleaire

def collect_prod_nuc(meta):
    ds = "production-nette-nucleaire"
    rows = export_json(ds, order_by="horodate")
    if not rows:
        raise CollecteError("export vide")
    monthly = defaultdict(float)
    monthly_n = defaultdict(int)
    annual = defaultdict(float)
    annual_n = defaultdict(int)
    last = None
    for x in rows:
        v = num(x.get("production_nette"))
        if v is None or not x.get("horodate"):
            continue
        t = parse_dt(x["horodate"]).astimezone(PARIS)
        monthly[(t.year, t.month)] += v
        monthly_n[(t.year, t.month)] += 1
        annual[t.year] += v
        annual_n[t.year] += 1
        last = x
    months = sorted(monthly)
    # Un mois est complet si le mois suivant existe dans la série.
    mensuel = []
    for i, k in enumerate(months):
        # Mois complet si le mois suivant est présent, ou si la dernière heure
        # du mois (23:00 heure de Paris, convention débutante) est atteinte.
        ny, nm = (k[0] + 1, 1) if k[1] == 12 else (k[0], k[1] + 1)
        fin_mois = datetime(ny, nm, 1, tzinfo=PARIS) - timedelta(hours=1)
        complet = (i + 1 < len(months)) or (parse_dt(last["horodate"]).astimezone(PARIS) >= fin_mois)
        mensuel.append({
            "mois": f"{k[0]:04d}-{k[1]:02d}",
            "production_gwh": round(monthly[k], 1),
            "heures": monthly_n[k],
            "complet": complet,
        })
    years = sorted(annual)
    annuel = []
    for y in years:
        if y < 2001:
            continue
        annuel.append({
            "annee": y,
            "production_gwh": round(annual[y], 1),
            "production_twh": round(annual[y] / 1000.0, 2),
            "heures": annual_n[y],
            "complet": y < years[-1],
        })
    last_dt = parse_dt(last["horodate"])
    entry = base_entry(ds, meta)
    entry.update({
        "status": "ok",
        "record_count": len(rows),
        "unite_source": "GWh par heure (production nette moyennée au pas horaire)",
        "convention": "convention débutante (l'horodatage marque le début de l'heure) ; définition exacte de « nette » non vérifiée",
        "dernier_point": {
            "t_utc": iso_utc(last_dt),
            "t_paris": iso_paris(last_dt),
            "production_gwh": num(last.get("production_nette")),
        },
        "dernier_point_label_paris": label_paris(last_dt),
        "mensuel": mensuel[-36:],
        "annuel": annuel[-15:],
        "notes": [
            "Agrégation mensuelle et annuelle par mois et année civils de Paris, somme des valeurs horaires en GWh.",
            "Ne pas rapprocher directement d'éCO2mix tant que la convention « nette » n'est pas vérifiée.",
        ],
    })
    return entry


# ------------------------------------------------------ parc-prod-par-filiere

def collect_parc(meta):
    ds = "parc-prod-par-filiere"
    rows = export_json(ds, order_by="annee")
    out = []
    for x in sorted(rows, key=lambda r: str(r.get("annee"))):
        annee = str(x.get("annee"))[:4]
        out.append({
            "annee": int(annee),
            "parc_nucleaire_mw": num(x.get("parc_nucleaire")),
            "parc_thermique_fossile_mw": num(x.get("parc_thermique_fossile")),
            "parc_fioul_mw": num(x.get("parc_fioul")),
            "parc_charbon_mw": num(x.get("parc_charbon")),
            "parc_gaz_mw": num(x.get("parc_gaz")),
            "parc_hydraulique_mw": num(x.get("parc_hydraulique")),
            "parc_solaire_mw": num(x.get("parc_solaire")),
            "parc_eolien_mw": num(x.get("parc_eolien")),
            "parc_bioenergie_mw": num(x.get("parc_bioenergie")),
        })
    if not out:
        raise CollecteError("parc vide")
    entry = base_entry(ds, meta)
    entry.update({
        "status": "ok",
        "record_count": len(out),
        "definition": "parc installé au 31 décembre de chaque année, en MW",
        "derniere_annee": out[-1],
        "series": out,
        "notes": [
            "Les champs parc_fioul, parc_charbon et parc_gaz sont de type texte dans la source (virgule décimale, « NC » pour non communiqué) ; « NC » est converti en null.",
        ],
    })
    return entry


# ------------------------------------------------ imports-exports-commerciaux

def collect_imports_exports(meta):
    ds = "imports-exports-commerciaux"
    rows = export_json(ds)
    if not rows:
        raise CollecteError("export vide")
    groups = defaultdict(list)
    lignes_nulles = 0
    for x in rows:
        vals = [num(x.get(c)) for c in DIR_COLS]
        if not x.get("date") or any(v is None for v in vals):
            lignes_nulles += 1
            continue
        groups[(x["date"], x.get("position"))].append(sum(vals))
    # De 2014 à 2024, deux lignes distinctes portent la même date et la même
    # position (deux demi-heures). Contrôle croisé avec éCO2mix : l'énergie
    # horaire correspond alors à la moyenne des deux lignes, pas à leur somme.
    per_day = defaultdict(lambda: {"mwh": 0.0, "heures": 0, "demi_heures": 0, "positions": set()})
    doubled_years = set()
    for (d, pos), nets in groups.items():
        day = per_day[d]
        day["mwh"] += sum(nets) / len(nets)
        day["heures"] += 1
        if len(nets) > 1:
            day["demi_heures"] += 1
            doubled_years.add(d[:4])
    days = sorted(per_day)
    daily = []
    for d in days:
        v = per_day[d]
        daily.append({
            "date": d,
            "solde_net_exportateur_mwh": round(v["mwh"], 1),
            "positions": v["heures"],
            "positions_dedoublees": v["demi_heures"],
        })
    annual = defaultdict(lambda: {"mwh": 0.0, "jours": 0})
    for d in days:
        annual[d[:4]]["mwh"] += per_day[d]["mwh"]
        annual[d[:4]]["jours"] += 1
    annuel = [{
        "annee": int(y),
        "solde_net_exportateur_twh": round(annual[y]["mwh"] / 1e6, 2),
        "jours": annual[y]["jours"],
    } for y in sorted(annual)]
    totals_non_null = records(ds, limit=0, where="export_france is not null or import_france is not null")["total_count"]
    entry = base_entry(ds, meta)
    entry.update({
        "status": "ok",
        "record_count": len(rows),
        "lignes_incompletes_exclues": lignes_nulles,
        "premiere_date": days[0],
        "derniere_date": days[-1],
        "unite_source": "MWh par ligne (description ODRE : « au pas horaire »)",
        "convention_signe": (
            "Colonnes directionnelles : les colonnes « FR vers … » sont positives ou nulles ; les colonnes « … vers FR » "
            "et « CWE/Core->FR » sont négatives ou nulles (constaté sur l'ensemble du jeu). Solde net exportateur = somme "
            "des dix colonnes directionnelles. Contrôle croisé : le solde 2025 ainsi calculé est cohérent avec le solde "
            "commercial net exportateur d'éCO2mix consolidé et avec le repère RTE de 92,3 TWh (Bilan électrique 2025)."
        ),
        "colonnes_totales": {
            "export_france_import_france_renseignees": totals_non_null,
            "note": "Les colonnes export_france et import_france ne sont pas utilisées.",
        },
        "annees_positions_dedoublees": sorted(int(y) for y in doubled_years),
        "annuel": annuel,
        "quotidien_recent": daily[-120:],
        "notes": [
            "Échanges commerciaux (contractuels), à ne pas confondre avec les échanges physiques.",
            "Les jours de passage à l'heure d'hiver comportent une position 25 et parfois une position vide (heure répétée) ; elles sont conservées.",
            "Pour les années à positions dédoublées, l'énergie horaire est la moyenne des deux lignes (contrôle croisé avec éCO2mix).",
        ],
    })
    return entry


# --------------------------------------- extremas-quotidiens-flux-commerciaux

def collect_extremas(meta):
    ds = "extremas-quotidiens-flux-commerciaux"
    rows = export_json(ds, order_by="date")
    rows = sorted([x for x in rows if x.get("date")], key=lambda x: x["date"])
    if not rows:
        raise CollecteError("export vide")
    series = [{
        "date": x["date"],
        "solde_min_mw": num(x.get("solde_min")),
        "solde_max_mw": num(x.get("solde_max")),
        "temperature_moy_c": num(x.get("temperature_moy")),
    } for x in rows]
    entry = base_entry(ds, meta)
    entry.update({
        "status": "ok",
        "record_count": len(series),
        "premiere_date": series[0]["date"],
        "derniere_date": series[-1]["date"],
        "dernier_jour": series[-1],
        "convention_signe": (
            "Solde commercial sur l'ensemble des frontières, positif = exportateur, négatif = importateur. "
            "Contrôle croisé : sur plusieurs jours testés, solde_min et solde_max coïncident, à 1 MW près, avec le minimum "
            "et le maximum journaliers de − somme(ech_comm_*) d'éCO2mix (demi-heure ou quart d'heure)."
        ),
        "series_recentes": series[-120:],
        "notes": [
            "solde_min < 0 signifie qu'au moins un pas de temps de la journée a été importateur net au sens commercial.",
        ],
    })
    return entry


COLLECTORS = {
    "eco2mix-national-tr": collect_tr,
    "eco2mix-national-cons-def": collect_cons_def,
    "production-nette-nucleaire": collect_prod_nuc,
    "parc-prod-par-filiere": collect_parc,
    "imports-exports-commerciaux": collect_imports_exports,
    "extremas-quotidiens-flux-commerciaux": collect_extremas,
}


def load_previous():
    try:
        with open(OUT, encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return None


def build_kpis(dsets):
    k = {}
    tr = dsets.get("eco2mix-national-tr") or {}
    if tr.get("latest"):
        l = tr["latest"]
        k["dernier_point_temps_reel"] = {
            "horodatage_paris": l["t_paris"],
            "libelle_paris": tr.get("latest_label_paris"),
            "statut": "temps réel (provisoire)",
            "source": "eco2mix-national-tr",
        }
        k["consommation_mw"] = l.get("consommation")
        k["nucleaire_mw"] = l.get("nucleaire")
        k["nucleaire_part_production_pct"] = tr.get("nucleaire_part_production_pct")
        k["production_totale_mw"] = l.get("production_totale_mw")
        k["taux_co2_g_par_kwh"] = l.get("taux_co2")
        k["ech_physiques_mw"] = l.get("ech_physiques")
        k["ech_physiques_sens"] = sens(l.get("ech_physiques"))
        k["solde_commercial_mw"] = l.get("solde_commercial_mw")
        k["solde_commercial_sens"] = sens(l.get("solde_commercial_mw"))
    parc = dsets.get("parc-prod-par-filiere") or {}
    if parc.get("derniere_annee"):
        k["parc_nucleaire_installe_mw"] = parc["derniere_annee"].get("parc_nucleaire_mw")
        k["parc_nucleaire_annee"] = parc["derniere_annee"].get("annee")
    cd = dsets.get("eco2mix-national-cons-def") or {}
    if cd.get("latest"):
        k["dernier_point_consolide"] = {
            "horodatage_paris": cd["latest"]["t_paris"],
            "libelle_paris": cd.get("latest_label_paris"),
            "nature": cd.get("latest_nature"),
            "source": "eco2mix-national-cons-def",
        }
    return k


def main():
    now = datetime.now(timezone.utc)
    previous = load_previous() or {}
    prev_ds = previous.get("datasets") or {}
    dsets = {}
    failures = 0
    for ds in DATASETS:
        try:
            meta = metadata(ds)
            if not licence_ok(meta["license"]):
                raise CollecteError(f"licence déclarée non conforme : {meta['license']!r}")
            if meta["missing_fields"]:
                raise CollecteError(f"colonnes attendues absentes : {meta['missing_fields']}")
            entry = COLLECTORS[ds](meta)
            entry["recupere_le_utc"] = iso_utc(datetime.now(timezone.utc))
            dsets[ds] = entry
            print(f"[ok] {ds}: record_count={entry['record_count']} licence={meta['license']}")
        except Exception as exc:
            failures += 1
            msg = str(exc)
            prev = prev_ds.get(ds)
            if prev and prev.get("status") in ("ok", "conserve_precedent"):
                kept = dict(prev)
                kept["status"] = "conserve_precedent"
                kept["avertissement"] = f"{label_paris(now)} : collecte en échec ({msg}). Dernière version valide conservée."
                dsets[ds] = kept
                print(f"[conserve_precedent] {ds}: {msg}", file=sys.stderr)
            else:
                dsets[ds] = {
                    "dataset_id": ds,
                    "status": "erreur",
                    "source_url": f"{API}/{ds}/records",
                    "dataset_page": f"{EXPLORE}/{ds}/",
                    "record_count": 0,
                    "erreur": msg,
                }
                print(f"[erreur] {ds}: {msg}", file=sys.stderr)

    snapshot = {
        "projet": "energie-france-ouvert",
        "generated_at_utc": iso_utc(now),
        "generated_at_paris": iso_paris(now),
        "generated_at_paris_label": label_paris(now),
        "licence_donnees": {
            "nom": "Licence Ouverte v2.0 (Etalab)",
            "url": "https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf",
            "attribution": "Source : RTE, via ODRE (odre.opendatasoft.com), Licence Ouverte v2.0 (Etalab).",
        },
        "prix_spot_france": {
            "inclus": False,
            "motif": "Prix spot français exclus de la première version pour des raisons de licence (données propriété d'EPEX SPOT SE et Nord Pool AS).",
        },
        "datasets": dsets,
        "kpis": build_kpis(dsets),
    }
    ok_count = sum(1 for d in dsets.values() if d.get("status") == "ok")
    if ok_count == 0 and not previous:
        print("Aucune source disponible et aucun snapshot précédent : fichier non écrit.", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(snapshot, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    os.replace(tmp, OUT)
    print(f"snapshot écrit : {OUT} ({ok_count}/{len(DATASETS)} jeux à jour)")
    return 0 if failures < len(DATASETS) else 1


if __name__ == "__main__":
    sys.exit(main())
