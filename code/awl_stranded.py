#!/usr/bin/env python3
"""
AWL addressable-biomass screen: biomass suited to gaseous-CO2 capture that is too far from geologic
CO2 storage for gaseous-CO2 transport to be cost-effective, by US state and European country.
Side analysis of the BiCRS Atlas. Run with python3.13 (needs shapely, scipy) after
build_transport_variants.py.

Storage references (how "storage" is defined):
  existing_wells              Atlas multimodal least-cost routing (truck/rail/ship/barge, no pipelines)
                              from each county / NUTS-2 centroid to the cheapest OPERATING or ISSUED
                              store (EU: operating or under construction).
  existing_and_planned_wells  same, to the cheapest store of ANY status: adds draft and pending Class VI
                              applications (US), planned EU projects, prospective salt caverns.
  geologic_basins             wells can be drilled anywhere inside a mapped storage formation (NATCARB
                              saline polygons, US; CO2StoP units, Europe; plus store points). 0.1-degree
                              grid, feedstock spread uniformly over each region; $0 transport inside a
                              formation; outside, Atlas mode rates (min of truck, or rail with 25 km
                              truck drayage at each end) plus $25/t liquefaction for gaseous CO2.
  geologic_basins_truck_only  as geologic_basins, trucking only.

Versions (what can escape the AWL pool):
  no_biooil                   every gaseous-CO2 stream with delivered CO2 cost > T is AWL-addressable.
  with_biooil                 dry residues leave the pool if pyrolysis bio-oil reaches an injection site
                              for <= T per tCO2 stored (Atlas bio-oil destinations: any US Class V/VI
                              well; in Europe only UK salt caverns). MSW and wet streams stay.
  with_biooil_and_htl         as with_biooil; wet streams also leave via HTL bio-crude.
  with_biooil_at_co2_stores   (well references only) as with_biooil, but bio-oil may also be injected at
                              the CO2 stores; matters in Europe only.

Feedstock and CDR conventions are the Atlas engine's (scripts/engine_core.py: stream_co2, pathway
cdr_efficiency): dry residues -> BECCS 0.80; residual biogenic MSW -> WtE+CCS 0.55; managed manure +
biosolids -> AD+CCS all-carbon 0.40. Gross potentials, not gated by existing plants.
Thresholds T = $50 / $66 (central) / $100 per tCO2 delivered.
"""
import csv
import json
import os
import re
import sys
from collections import defaultdict

import numpy as np
from scipy.spatial import cKDTree
from shapely import contains_xy
from shapely.geometry import shape
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from engine_core import PATHWAYS, FOREST_TCO2_PER_ODT, ODT_TO_CO2, stream_co2  # noqa: E402
from transport_common import MODES, CO2_LIQUEFACTION_USD_PER_T, PAYLOAD_MASS_PER_TCO2  # noqa: E402

PROC = os.path.join(ROOT, "data", "processed")
GEO = os.path.join(ROOT, "data", "geo")
OUT = os.path.join(HERE, "results", "stranded")
TRANS = os.path.join(OUT, "transport")
R_KM = 6371.0
GRID = 0.1
DRAY_KM = 25.0
THRESHOLDS = (50, 66, 100)
CENTRAL_T = 66
WELL_REFS = {"existing_wells": "existing", "existing_and_planned_wells": "existing_planned"}
BASIN_REFS = {"geologic_basins": True, "geologic_basins_truck_only": False}   # value = rail allowed
REFS = (*WELL_REFS, *BASIN_REFS)
VERSIONS = ("no_biooil", "with_biooil", "with_biooil_and_htl", "with_biooil_at_co2_stores")
EFF = {"dry": PATHWAYS["beccs"]["cdr_efficiency"], "msw": PATHWAYS["wte_ccs"]["cdr_efficiency"],
       "wet": PATHWAYS["ad_ccs"]["cdr_efficiency"]}
M_BIO, M_HTL = PAYLOAD_MASS_PER_TCO2["bio_oil"], PAYLOAD_MASS_PER_TCO2["bio_oil_htl"]

US_STATE = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
            "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "DC": "District of Columbia",
            "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois",
            "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
            "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
            "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
            "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
            "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon",
            "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
            "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia",
            "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"}
EU_NAME = {"AUT": "Austria", "BEL": "Belgium", "BGR": "Bulgaria", "CYP": "Cyprus", "CZE": "Czechia",
           "DEU": "Germany", "DNK": "Denmark", "ESP": "Spain", "EST": "Estonia", "FIN": "Finland",
           "FRA": "France", "GBR": "United Kingdom", "GRC": "Greece", "HRV": "Croatia", "HUN": "Hungary",
           "IRL": "Ireland", "ITA": "Italy", "LTU": "Lithuania", "LUX": "Luxembourg", "LVA": "Latvia",
           "MLT": "Malta", "NLD": "Netherlands", "NOR": "Norway", "POL": "Poland", "PRT": "Portugal",
           "ROU": "Romania", "SVK": "Slovakia", "SVN": "Slovenia", "SWE": "Sweden"}


# ---------------------------------------------------------------- geometry helpers
def xyz(lon, lat):
    lon, lat = np.radians(lon), np.radians(lat)
    return np.column_stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])


def chord_to_km(c):
    return 2.0 * R_KM * np.arcsin(np.clip(c / 2.0, 0, 1))


def js_geojson(path):
    t = open(path).read()
    return json.loads(re.search(r"=\s*(\{.*\})\s*;?\s*$", t, re.S).group(1))


def boundary_pts(geoms):
    """Formation edges, densified to ~0.05 degree so nearest-edge distances are good to ~5 km."""
    pts = []
    for g in geoms:
        for poly in getattr(g, "geoms", [g]):
            for ring in [poly.exterior, *poly.interiors]:
                c = np.asarray(ring.coords)[:, :2]
                seg = np.diff(c, axis=0)
                n = np.maximum(1, np.ceil(np.hypot(*seg.T) / 0.05).astype(int))
                for (x0, y0), (dx, dy), k in zip(c[:-1], seg, n):
                    t = np.arange(k) / k
                    pts.append(np.column_stack([x0 + dx * t, y0 + dy * t]))
    return np.vstack(pts)


# ---------------------------------------------------------------- cost model (basin references)
def haul(d_km, rail_ok=True):
    """$/t moved over great-circle distance d (Atlas MODES; detour factors included)."""
    tr, ra = MODES["truck"], MODES["rail"]
    truck = tr["handling_usd_per_t"] + tr["usd_per_tkm"] * tr["detour"] * d_km
    dray = tr["handling_usd_per_t"] + tr["usd_per_tkm"] * tr["detour"] * DRAY_KM
    rail = 2 * dray + ra["handling_usd_per_t"] + ra["usd_per_tkm"] * ra["detour"] * d_km
    return np.where(d_km <= 0, 0.0, np.minimum(truck, rail) if rail_ok else truck)


def cost_co2(d, rail_ok=True):
    return np.where(d <= 0, 0.0, CO2_LIQUEFACTION_USD_PER_T + haul(d, rail_ok))


# ---------------------------------------------------------------- data
def load_scope(scope):
    tag = "us" if scope == "US" else "eu"
    feeds = "feedstocks_us_county.json" if scope == "US" else "feedstocks_eu_nuts.json"
    geo = "us_counties.json" if scope == "US" else "eu_nuts.json"
    f = {r["id"]: r for r in json.load(open(os.path.join(PROC, feeds)))}
    g = {ft["properties"]["id"]: shape(ft["geometry"]).buffer(0)
         for ft in json.load(open(os.path.join(GEO, geo)))["features"]}
    t = {ref: json.load(open(os.path.join(TRANS, f"transport_{tag}_{v}.json")))
         for ref, v in WELL_REFS.items()}
    return f, g, t


def storage_geometry(scope):
    """(formation polygons, CO2-store points, injection-only points) for the basin references."""
    if scope == "US":
        polys = [shape(ft["geometry"]).buffer(0) for ft in
                 js_geojson(os.path.join(GEO, "geometry_us_basins.js"))["features"]]
        wells = json.load(open(os.path.join(PROC, "wells_us.json")))
        co2 = [(w["lon"], w["lat"]) for w in wells if w.get("well_class") != "V"]
        inj = [(w["lon"], w["lat"]) for w in wells if w.get("well_class") == "V"]
    else:
        polys = [shape(ft["geometry"]).buffer(0) for ft in
                 js_geojson(os.path.join(GEO, "geometry_eu_storage.js"))["features"]]
        pr = json.load(open(os.path.join(PROC, "storage_projects_eu.json")))
        co2 = [(p["lon"], p["lat"]) for p in pr if p.get("storage_type") != "salt_cavern"]
        inj = [(p["lon"], p["lat"]) for p in pr if p.get("storage_type") == "salt_cavern"]
    return polys, np.asarray(co2, float), np.asarray(inj, float).reshape(-1, 2)


def grid_distances(geom, poly_union, poly_tree, t_co2pts, t_injpts):
    """Distances (km) from a region's 0.1-degree grid points to the nearest CO2 store / injection
    site (0 inside a formation), and area weights summing to 1."""
    x0, y0, x1, y1 = geom.bounds
    X, Y = np.meshgrid(np.arange(np.floor(x0 / GRID) * GRID + GRID / 2, x1, GRID),
                       np.arange(np.floor(y0 / GRID) * GRID + GRID / 2, y1, GRID))
    X, Y = X.ravel(), Y.ravel()
    m = contains_xy(geom, X, Y) if len(X) else np.zeros(0, bool)
    if m.sum() == 0:                         # tiny region: one representative point
        pt = geom.representative_point()
        X, Y = np.array([pt.x]), np.array([pt.y])
    else:
        X, Y = X[m], Y[m]
    P = xyz(X, Y)
    inside = contains_xy(poly_union, X, Y)
    d_poly = np.where(inside, 0.0, chord_to_km(poly_tree.query(P)[0]))
    d_co2 = np.minimum(d_poly, chord_to_km(t_co2pts.query(P)[0]))
    d_inj = np.minimum(d_co2, chord_to_km(t_injpts.query(P)[0])) if t_injpts is not None else d_co2
    w = np.cos(np.radians(Y))
    return d_co2, d_inj, w / w.sum()


def _c(x):
    return np.inf if x is None else x


# ---------------------------------------------------------------- main
def main():
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for scope in ("US", "Europe"):
        feeds, geoms, trans = load_scope(scope)
        polys, co2pts, injpts = storage_geometry(scope)
        poly_tree = cKDTree(xyz(*boundary_pts(polys).T))
        poly_union = unary_union(polys)
        t_co2 = cKDTree(xyz(*co2pts.T))
        t_inj = cKDTree(xyz(*injpts.T)) if len(injpts) else None
        print(f"{scope}: {len(feeds)} regions | {len(polys)} formations | "
              f"{len(co2pts)} CO2 store pts | {len(injpts)} injection-only pts")
        for rid, rec in feeds.items():
            s = stream_co2(rec)
            co2 = {"dry": s["ag"] + s["forestry"], "msw": s["msw"], "wet": s["manure"] + s["wwtp"]}
            odt = {"dry": s["ag"] / ODT_TO_CO2 + s["forestry"] / FOREST_TCO2_PER_ODT,
                   "wet": (s["manure"] + s["wwtp"]) / ODT_TO_CO2}
            unit = (US_STATE.get(rec["state"], rec["state"]) if scope == "US"
                    else EU_NAME.get(rec["parent"], rec["parent"]))
            row = {"id": rid, "name": rec["name"], "scope": scope, "unit": unit,
                   **{f"co2_{k}": v for k, v in co2.items()}, **{f"odt_{k}": v for k, v in odt.items()}}
            # well references: one centroid cost per region (stranded share 0 or 1)
            for ref, tr in trans.items():
                t = tr[rid]
                c_co2 = _c(t["access_co2_usd"])
                c_bio, c_htl = _c(t["by_payload"]["bio_oil"]), _c(t["by_payload"]["bio_oil_htl"])
                c_bio_any = min(c_bio, M_BIO * (c_co2 - CO2_LIQUEFACTION_USD_PER_T))
                row[f"{ref}_co2_usd"] = None if c_co2 == np.inf else c_co2
                row[f"{ref}_co2_dest"] = t.get("co2_dest_well")
                row[f"{ref}_biooil_usd"] = None if c_bio == np.inf else c_bio
                for T in THRESHOLDS:
                    gas = float(c_co2 > T)
                    row[f"{ref}_T{T}"] = {"gas": gas, "bio": gas * (c_bio > T), "htl": gas * (c_htl > T),
                                          "bio_any": gas * (c_bio_any > T)}
            # basin references: area-weighted share of grid points
            d_co2, d_inj, w = grid_distances(geoms[rid], poly_union, poly_tree, t_co2, t_inj)
            row["basin_share_inside_formation"] = float((w * (d_co2 <= 0)).sum())
            row["basin_share_within_100mi"] = float((w * (d_co2 <= 160.934)).sum())
            for ref, rail_ok in BASIN_REFS.items():
                cg = cost_co2(d_co2, rail_ok)
                cb, ch = M_BIO * haul(d_inj, rail_ok), M_HTL * haul(d_inj, rail_ok)
                for T in THRESHOLDS:
                    gas = cg > T
                    fb = float((w * (gas & (cb > T))).sum())
                    row[f"{ref}_T{T}"] = {"gas": float((w * gas).sum()), "bio": fb,
                                          "htl": float((w * (gas & (ch > T))).sum()), "bio_any": fb}
            rows.append(row)

    def stranded(r, ref, T, version):
        f = r[f"{ref}_T{T}"]
        f_dry = {"no_biooil": f["gas"], "with_biooil": f["bio"], "with_biooil_and_htl": f["bio"],
                 "with_biooil_at_co2_stores": f["bio_any"]}[version]
        f_wet = f["htl"] if version == "with_biooil_and_htl" else f["gas"]
        return {"dry": r["co2_dry"] * EFF["dry"] * f_dry, "msw": r["co2_msw"] * EFF["msw"] * f["gas"],
                "wet": r["co2_wet"] * EFF["wet"] * f_wet,
                "odt_dry": r["odt_dry"] * f_dry, "odt_wet": r["odt_wet"] * f_wet}

    def versions_for(ref):
        return VERSIONS if ref in WELL_REFS else VERSIONS[:3]

    # ---- aggregate to state / country and scope totals
    agg = defaultdict(lambda: defaultdict(float))
    for r in rows:
        cdr_r = sum(r[f"co2_{k}"] * EFF[k] for k in EFF)
        for key in ((r["scope"], r["unit"]), (r["scope"], "TOTAL")):
            a = agg[key]
            a["cdr_all"] += cdr_r
            for k in EFF:
                a[f"cdr_all_{k}"] += r[f"co2_{k}"] * EFF[k]
            a["odt_dry_all"] += r["odt_dry"]
            a["odt_wet_all"] += r["odt_wet"]
            a["cdr_inside_formation"] += cdr_r * r["basin_share_inside_formation"]
            a["cdr_within_100mi"] += cdr_r * r["basin_share_within_100mi"]
            for ref in REFS:
                for T in THRESHOLDS:
                    for v in versions_for(ref):
                        s = stranded(r, ref, T, v)
                        p = (ref, T, v)
                        a[p + ("total",)] += s["dry"] + s["msw"] + s["wet"]
                        for k, val in s.items():
                            a[p + (k,)] += val

    order = sorted(agg, key=lambda k: (k[0] != "US", k[1] == "TOTAL",
                                       -agg[k][("existing_and_planned_wells", CENTRAL_T, "no_biooil", "total")]))
    r3 = lambda x: round(x, 3)

    # long CSV: every reference x threshold x version, split by stream
    with open(os.path.join(OUT, "stranded_all_cases.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["scope", "state_or_country", "storage_reference", "threshold_usd_per_tco2", "version",
                     "stranded_cdr_mtco2_per_yr", "stranded_cdr_dry_residues_mtco2_per_yr",
                     "stranded_cdr_msw_mtco2_per_yr", "stranded_cdr_wet_mtco2_per_yr",
                     "stranded_dry_residues_mt_drymatter_per_yr", "stranded_wet_feedstock_mt_drymatter_per_yr",
                     "all_gaseous_cdr_mtco2_per_yr", "stranded_share_of_all_gaseous"])
        for key in order:
            a = agg[key]
            for ref in REFS:
                for T in THRESHOLDS:
                    for v in versions_for(ref):
                        p = (ref, T, v)
                        wr.writerow([key[0], key[1], ref, T, v, r3(a[p + ("total",)]), r3(a[p + ("dry",)]),
                                     r3(a[p + ("msw",)]), r3(a[p + ("wet",)]), r3(a[p + ("odt_dry",)]),
                                     r3(a[p + ("odt_wet",)]), r3(a["cdr_all"]),
                                     r3(a[p + ("total",)] / a["cdr_all"]) if a["cdr_all"] else 0])

    # headline CSV: central threshold, the two main versions, one row per state / country
    with open(os.path.join(OUT, f"stranded_by_state_country_T{CENTRAL_T}.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["scope", "state_or_country", "all_gaseous_cdr_mtco2_per_yr",
                     "all_dry_residues_mt_drymatter_per_yr"]
                    + [f"{ref}_{v}_mtco2_per_yr" for ref in REFS for v in ("no_biooil", "with_biooil")])
        for key in order:
            a = agg[key]
            wr.writerow([key[0], key[1], round(a["cdr_all"], 2), round(a["odt_dry_all"], 2)]
                        + [round(a[(ref, CENTRAL_T, v, "total")], 2)
                           for ref in REFS for v in ("no_biooil", "with_biooil")])

    json.dump(rows, open(os.path.join(OUT, "stranded_by_region.json"), "w"))

    for scope in ("US", "Europe"):
        a = agg[(scope, "TOTAL")]
        print(f"\n{scope}: all gaseous CDR {a['cdr_all']:.1f} Mt/yr (dry {a['cdr_all_dry']:.1f}, "
              f"msw {a['cdr_all_msw']:.1f}, wet {a['cdr_all_wet']:.1f}); dry residues {a['odt_dry_all']:.1f} "
              f"Mt; inside formation {a['cdr_inside_formation']:.1f}, <=100 mi {a['cdr_within_100mi']:.1f}")
        for ref in REFS:
            for T in THRESHOLDS:
                print(f"  {ref:27s} ${T:3d}: " + " | ".join(
                    f"{v} {a[(ref, T, v, 'total')]:6.1f}" for v in versions_for(ref)))


if __name__ == "__main__":
    main()
