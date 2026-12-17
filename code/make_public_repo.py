#!/usr/bin/env python3
"""
Assemble the public repo for the AWL stranded-biomass analysis: render README.md from
repo/README.template.md with every number taken from the result CSVs, and copy data + code.
Usage: python3.13 analysis/awl/make_public_repo.py <target_dir>
"""
import csv
import datetime
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RES = os.path.join(HERE, "results", "stranded")
T = "66"
REF_LABEL = {"existing_wells": "Existing wells", "existing_and_planned_wells": "Existing + planned wells",
             "geologic_basins": "Geologic basins", "geologic_basins_truck_only": "Geologic basins, truck only"}
VER_LABEL = {"no_biooil": "no bio-oil", "with_biooil": "with bio-oil"}

L = list(csv.DictReader(open(os.path.join(RES, "stranded_all_cases.csv"))))
H = list(csv.DictReader(open(os.path.join(RES, f"stranded_by_state_country_T{T}.csv"))))
R = json.load(open(os.path.join(RES, "stranded_by_region.json")))
IDX = {(x["scope"], x["state_or_country"], x["storage_reference"], x["threshold_usd_per_tco2"], x["version"]): x
       for x in L}


def tot(scope, ref, t, v, field="stranded_cdr_mtco2_per_yr"):
    return float(IDX[(scope, "TOTAL", ref, t, v)][field])


def geo_share(scope, key):
    from importlib import util
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    from engine_core import PATHWAYS
    eff = {"dry": PATHWAYS["beccs"]["cdr_efficiency"], "msw": PATHWAYS["wte_ccs"]["cdr_efficiency"],
           "wet": PATHWAYS["ad_ccs"]["cdr_efficiency"]}
    num = den = 0.0
    for r in R:
        if r["scope"] == scope:
            c = sum(r[f"co2_{k}"] * e for k, e in eff.items())
            num += c * r[key]
            den += c
    return num / den


def f1(x):
    return f"{float(x):.1f}"


def table_headline():
    out = ["| | US | Europe |", "|---|---|---|"]
    a_us = float(IDX[("US", "TOTAL", "existing_wells", T, "no_biooil")]["all_gaseous_cdr_mtco2_per_yr"])
    a_eu = float(IDX[("Europe", "TOTAL", "existing_wells", T, "no_biooil")]["all_gaseous_cdr_mtco2_per_yr"])
    out.append(f"| All gaseous-CO₂ biomass | {a_us:.0f} | {a_eu:.0f} |")
    for ref in REF_LABEL:
        for v in VER_LABEL:
            cells = []
            for sc in ("US", "Europe"):
                x = IDX[(sc, "TOTAL", ref, T, v)]
                cells.append(f"{float(x['stranded_cdr_mtco2_per_yr']):.0f} "
                             f"({float(x['stranded_share_of_all_gaseous']):.0%})")
            bold = ref == "existing_and_planned_wells"
            lab = f"{REF_LABEL[ref]}, {VER_LABEL[v]}"
            out.append(f"| {'**' + lab + '**' if bold else lab} | " + " | ".join(
                f"**{c}**" if bold else c for c in cells) + " |")
    out.append("\nStranded CDR in Mt CO₂/yr (share of all gaseous-CO₂ biomass in brackets).")
    return "\n".join(out)


def table_sensitivity():
    out = ["| Storage reference | Version | US $50 | US $66 | US $100 | Europe $50 | Europe $66 | Europe $100 |",
           "|---|---|---|---|---|---|---|---|"]
    for ref in REF_LABEL:
        for v in ("no_biooil", "with_biooil", "with_biooil_and_htl", "with_biooil_at_co2_stores"):
            if ("US", "TOTAL", ref, T, v) not in IDX:
                continue
            out.append(f"| {REF_LABEL[ref]} | `{v}` | " + " | ".join(
                f"{tot(sc, ref, t, v):.0f}" for sc in ("US", "Europe") for t in ("50", "66", "100")) + " |")
    return "\n".join(out)


def table_streams():
    out = ["| Scope | Storage reference | Version | Dry residues | Residual MSW | Wet | Total | Dry residues, Mt dry matter |",
           "|---|---|---|---|---|---|---|---|"]
    for sc in ("US", "Europe"):
        for ref in REF_LABEL:
            for v in VER_LABEL:
                x = IDX[(sc, "TOTAL", ref, T, v)]
                out.append(f"| {sc} | {REF_LABEL[ref]} | {VER_LABEL[v]} | {f1(x['stranded_cdr_dry_residues_mtco2_per_yr'])} | "
                           f"{f1(x['stranded_cdr_msw_mtco2_per_yr'])} | {f1(x['stranded_cdr_wet_mtco2_per_yr'])} | "
                           f"{f1(x['stranded_cdr_mtco2_per_yr'])} | {f1(x['stranded_dry_residues_mt_drymatter_per_yr'])} |")
    return "\n".join(out)


def table_units(scope):
    lab = "State" if scope == "US" else "Country"
    out = [f"| {lab} | All gaseous | Existing + planned, no bio-oil | Existing + planned, with bio-oil | "
           "Existing wells, no bio-oil | Existing wells, with bio-oil | Basins, no bio-oil | Basins, with bio-oil | "
           "Basins truck-only, no bio-oil | Basins truck-only, with bio-oil |",
           "|---" * 10 + "|"]
    rows = [x for x in H if x["scope"] == scope]
    rows.sort(key=lambda x: (x["state_or_country"] == "TOTAL",
                             -float(x["existing_and_planned_wells_no_biooil_mtco2_per_yr"]), x["state_or_country"]))
    cols = [f"{r}_{v}_mtco2_per_yr" for r in ("existing_and_planned_wells", "existing_wells",
                                               "geologic_basins", "geologic_basins_truck_only")
            for v in ("no_biooil", "with_biooil")]
    for x in rows:
        name = "**Total**" if x["state_or_country"] == "TOTAL" else x["state_or_country"]
        out.append(f"| {name} | {f1(x['all_gaseous_cdr_mtco2_per_yr'])} | " + " | ".join(f1(x[c]) for c in cols) + " |")
    return "\n".join(out)


def render(tpl):
    tables = {"headline": table_headline, "sensitivity": table_sensitivity, "streams": table_streams,
              "us": lambda: table_units("US"), "eu": lambda: table_units("Europe")}
    commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True,
                            text=True).stdout.strip()

    def sub(m):
        k = m.group(1)
        if k.startswith("TABLE:"):
            return tables[k[6:]]()
        if k == "DATE":
            return datetime.date.today().isoformat()
        if k == "COMMIT":
            return commit
        p = k.split("|")
        if p[1] == "100mi":
            return f"{geo_share(p[0], 'basin_share_within_100mi'):.0%}"
        if p[1] == "inside":
            return f"{geo_share(p[0], 'basin_share_inside_formation'):.0%}"
        sc, ref, t, v = p[:4]
        if len(p) == 5 and p[4] == "share":
            return f"{tot(sc, ref, t, v, 'stranded_share_of_all_gaseous'):.0%}"
        return f"{tot(sc, ref, t, v):.0f}"

    out = re.sub(r"\{\{([^}]+)\}\}", sub, tpl)
    assert "{{" not in out, "unrendered placeholder"
    return out


def main():
    dst = os.path.abspath(sys.argv[1])
    os.makedirs(os.path.join(dst, "data"), exist_ok=True)
    os.makedirs(os.path.join(dst, "code"), exist_ok=True)
    open(os.path.join(dst, "README.md"), "w").write(
        render(open(os.path.join(HERE, "repo", "README.template.md")).read()))
    for fn in ("stranded_by_state_country_T66.csv", "stranded_all_cases.csv", "stranded_by_region.json"):
        shutil.copy(os.path.join(RES, fn), os.path.join(dst, "data", fn))
    for fn in ("build_transport_variants.py", "awl_stranded.py", "make_public_repo.py"):
        shutil.copy(os.path.join(HERE, fn), os.path.join(dst, "code", fn))
    os.makedirs(os.path.join(dst, "code", "repo"), exist_ok=True)
    shutil.copy(os.path.join(HERE, "repo", "README.template.md"), os.path.join(dst, "code", "repo"))
    shutil.copy(os.path.join(HERE, "repo", "LICENSE"), os.path.join(dst, "LICENSE"))
    print("wrote", dst)


if __name__ == "__main__":
    main()
