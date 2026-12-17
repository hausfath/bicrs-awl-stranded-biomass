# How much biomass is out of reach of CO₂ storage? A first look at the AWL opportunity in BiCRS

Accelerated weathering of limestone (AWL) can store CO₂ without a geologic well. So its natural market
in biomass carbon removal is biomass that suits a gaseous-CO₂ capture pathway but is too far from
geologic storage to ship the CO₂ there cheaply. This repo estimates that pool for **US states** and
**European countries** (EU-27, UK, Norway). We give two versions: one without bio-oil, and one where
bio-oil (which is much cheaper to haul per tonne of CO₂) can take stranded dry residues to storage
instead.

This is a screening estimate built on the open [BiCRS Atlas](https://github.com/hausfath/biomass_map)
data and transport model. It is not a siting study. All figures are **Mt CO₂ per year that could be
captured**, unless noted.

## Headline (transport cost threshold $66/tCO₂)

{{TABLE:headline}}

How to read it:
- **The answer depends mainly on how far CO₂ storage gets built out, not on how much biomass there
  is.** Against today's wells, including those still in permitting, about
  {{US|existing_and_planned_wells|66|no_biooil|share}} (US) and
  {{Europe|existing_and_planned_wells|66|no_biooil|share}} (Europe) of gaseous-CO₂ biomass costs more
  than $66/t to connect. Yet {{US|100mi}} (US) and {{Europe|100mi}} (Europe) of it lies within 100 miles
  of a mapped storage formation, and {{US|inside}} / {{Europe|inside}} lies directly on top of one. If
  storage is developed across those formations, the stranded pool shrinks to
  {{US|geologic_basins|66|no_biooil}} (US) and {{Europe|geologic_basins|66|no_biooil}} (Europe) Mt/yr
  with truck and rail, or {{US|geologic_basins_truck_only|66|no_biooil}} and
  {{Europe|geologic_basins_truck_only|66|no_biooil}} with trucking only.
- **Planned wells change little.** Adding the draft and pending permits and planned projects in the
  Atlas to today's operating and permitted wells cuts the US pool from
  {{US|existing_wells|66|no_biooil}} to {{US|existing_and_planned_wells|66|no_biooil}} Mt/yr. Europe's
  falls from {{Europe|existing_wells|66|no_biooil}} to {{Europe|existing_and_planned_wells|66|no_biooil}}.
  The Atlas's US list of planned wells is short, though (see caveats).
- **Bio-oil removes most stranded dry residue.** What remains is mostly residual MSW (urban
  waste-to-energy) and manure/biosolids (anaerobic digestion). These are point sources and arguably AWL's
  most natural hosts. Europe keeps more dry residue only because the Atlas's sole European bio-oil
  injection sites are prospective UK salt caverns. There are no operating ones, so in Europe the
  *existing wells, with bio-oil* figure equals the no-bio-oil one.
- **Some regions stay stranded whatever storage gets built**, because there is no storage geology
  nearby. In the US: Minnesota, Iowa, Wisconsin, Maine, the interior Northwest, Alaska and Hawaii. In
  Europe: Finland and Sweden (the Fennoscandian shield), then Greece and Norway.

### Sensitivity to the cost threshold

{{TABLE:sensitivity}}

### Which feedstocks ($66/t)

{{TABLE:streams}}

## By US state ($66/t, Mt CO₂/yr)

{{TABLE:us}}

## By European country ($66/t, Mt CO₂/yr)

{{TABLE:eu}}

## Definitions

**Gaseous-CO₂ biomass.** This uses the Atlas engine's feedstock layers and capture efficiencies.
Potentials are gross technical potentials, not limited to places that already have a plant.

| Feedstock | Pathway | Share of feedstock biogenic CO₂ captured |
|---|---|---|
| Agricultural + forestry residues ("dry residues") | BECCS | 0.80 |
| Residual biogenic MSW (after recycling) | Waste-to-energy + CCS | 0.55 |
| Managed manure + wastewater biosolids ("wet") | Anaerobic digestion + CCS (all biogas carbon) | 0.40 |

**Too far = too expensive.** A stream is stranded if delivering its CO₂ to storage costs more than the
threshold: $66/tCO₂ centrally, with $50 and $100 as sensitivities. $66 and $100 are the Atlas's
"high cost" band edge and hard viability cap. They are not derived from AWL's own costs. The transport
model has no CO₂ pipelines. Captured CO₂ is liquefied ($25/t) and moved by the cheapest mix of truck,
rail, ship and barge, using real rail terminals, ports and rivers.

**Storage references** (the column prefixes in the CSVs):

| Name | Meaning |
|---|---|
| `existing_wells` | Cheapest route to an operating or issued Class VI / RR well (US), or an operating or under-construction CCS project (Europe). |
| `existing_and_planned_wells` | Cheapest route to a store of any status, adding draft and pending US permits, planned European projects, and prospective UK salt caverns (bio-oil only). |
| `geologic_basins` | Assumes a well could be drilled anywhere inside a mapped storage formation (NATCARB saline formations, US; CO2StoP units, Europe). Zero transport cost inside a formation; outside, truck or rail to the nearest edge. |
| `geologic_basins_truck_only` | As above, trucking only (more conservative). |

**Versions:**

| Name | Meaning |
|---|---|
| `no_biooil` | Every gaseous-CO₂ stream over the threshold counts. |
| `with_biooil` | Stranded dry residues drop out if pyrolysis bio-oil can reach an injection site for ≤ the threshold per tCO₂ stored (bio-oil moves 0.55 t per tCO₂, with no liquefaction). Bio-oil sites follow the Atlas: any US Class V/VI well; in Europe, only UK salt caverns. MSW and wet streams stay in. |
| `with_biooil_and_htl` | As `with_biooil`, and wet streams also drop out if HTL bio-crude can reach a site. |
| `with_biooil_at_co2_stores` | Well references only. As `with_biooil`, but bio-oil may also be injected at CO₂ storage projects. This only changes Europe. |

## Files

| File | Contents |
|---|---|
| `data/stranded_by_state_country_T66.csv` | One row per state or country at $66/t. Columns `{storage_reference}_{version}_mtco2_per_yr`, plus `all_gaseous_cdr_mtco2_per_yr` (everything before the distance test) and `all_dry_residues_mt_drymatter_per_yr`. |
| `data/stranded_all_cases.csv` | Long format: every storage reference × threshold ($50/66/100) × version, split by feedstock (dry / MSW / wet), with dry-matter tonnages and the stranded share. |
| `data/stranded_by_region.json` | Per US county and European NUTS-2 region: feedstock CO₂ by stream, delivered costs, destination store, and stranded fractions. |
| `code/` | The scripts (see Reproducing). |

## Caveats, largest first

1. **There are no pipelines in the transport model.** At Mt scale, a CO₂ pipeline costs far less than
   liquefying and trucking. The well-based numbers therefore overstate stranding, which flatters the
   AWL opportunity. The basin numbers lean the other way: they assume storage that does not exist
   yet, at zero transport cost inside a formation.
2. **The planned-well list is incomplete.** The Atlas holds 18 permitted or pending US and Canadian
   wells beyond those operating. EPA's
   [Class VI permit tracker](https://www.epa.gov/uic/current-class-vi-projects-under-review-epa) and
   the primacy states list many more applications. A fuller list would move the
   `existing_and_planned_wells` case toward the basin case.
3. **The basin case ignores formation quality, capacity, permitting time and policy.** Some European
   countries restrict onshore CO₂ storage (we have not checked their current status here). CO2StoP has
   no units for the Netherlands, Sweden or Finland, and few for France and Poland. Dutch biomass is
   still covered by the Porthos and Aramis project locations.
4. **The threshold is not AWL's cost.** The real comparison is AWL's own cost per tonne (limestone,
   seawater handling, reactor, monitoring), which we have not estimated. The bio-oil test is
   transport-only. It ignores bio-oil's lower carbon capture (0.65 against 0.80 for BECCS) and its
   different production cost.
5. **Resolution and siting.** Well costs use one centroid per US county or NUTS-2 region. The basin
   case spreads each region's feedstock evenly across its area. AWL's own siting needs (seawater
   access, limestone supply) are not applied. AWL retention losses are not netted.

## Data sources

The feedstock, storage and transport layers come from the BiCRS Atlas, which documents and builds
them in its own repo. Primary sources:
- US feedstocks: [DOE 2023 Billion-Ton Report](https://www.energy.gov/eere/bioenergy/2023-billion-ton-report-assessment-us-renewable-carbon-resources)
  state totals, disaggregated to counties with the USDA 2022 Census of Agriculture, Census population
  and USFS FIA.
- European feedstocks: JRC ENSPRESO biomass potentials (ENS_Med 2020, NUTS-2;
  [Zenodo mirror](https://zenodo.org/records/10356004), CC BY 4.0) and Eurostat population.
- US storage formations: DOE/NETL NATCARB saline formation polygons
  ([NETL EDX](https://edx.netl.doe.gov/)). US wells: EPA GHGRP Subpart RR and curated Class VI permits.
- European storage formations: JRC CO2StoP storage units
  ([SETIS download](https://setis.ec.europa.eu/document/download/786a884f-0b33-4789-b744-28004b16bd1a_en?filename=co2jrc_openformats.zip)).
  European storage projects are curated in the Atlas.
- Transport network: NTAD intermodal rail terminals, curated ports and rivers, and `searoute` sea
  distances (see the Atlas's `scripts/transport_common.py`).

Check each source's terms before you reuse its data. The code in this repo is MIT-licensed.

## Reproducing

The scripts run inside a checkout of the Atlas repo:

```bash
git clone https://github.com/hausfath/biomass_map.git
```

```bash
mkdir -p biomass_map/analysis/awl && cp code/*.py biomass_map/analysis/awl/
```

```bash
cd biomass_map && python3 analysis/awl/build_transport_variants.py && python3 analysis/awl/awl_stranded.py
```

This needs Python ≥ 3.11 with numpy, scipy and shapely ≥ 2. `build_transport_variants.py` re-runs the
Atlas routing with the two well rules and writes to `analysis/awl/results/stranded/transport/`. It
leaves the Atlas's own transport files untouched. `awl_stranded.py` writes the CSVs and the per-region
JSON. `make_public_repo.py` renders this README from those outputs, so every number above comes from
the CSVs.

*Generated {{DATE}} from Atlas commit {{COMMIT}}.*
