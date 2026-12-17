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

| | US | Europe |
|---|---|---|
| All gaseous-CO₂ biomass | 484 | 396 |
| Existing wells, no bio-oil | 375 (77%) | 283 (72%) |
| Existing wells, with bio-oil | 88 (18%) | 283 (72%) |
| **Existing + planned wells, no bio-oil** | **353 (73%)** | **275 (70%)** |
| **Existing + planned wells, with bio-oil** | **83 (17%)** | **102 (26%)** |
| Geologic basins, no bio-oil | 5 (1%) | 12 (3%) |
| Geologic basins, with bio-oil | 1 (0%) | 3 (1%) |
| Geologic basins, truck only, no bio-oil | 52 (11%) | 39 (10%) |
| Geologic basins, truck only, with bio-oil | 10 (2%) | 10 (3%) |

Stranded CDR in Mt CO₂/yr (share of all gaseous-CO₂ biomass in brackets).

How to read it:
- **The answer depends mainly on how far CO₂ storage gets built out, not on how much biomass there
  is.** Against today's wells, including those still in permitting, about
  73% (US) and
  70% (Europe) of gaseous-CO₂ biomass costs more
  than $66/t to connect. Yet 81% (US) and 86% (Europe) of it lies within 100 miles
  of a mapped storage formation, and 41% / 24% lies directly on top of one. If
  storage is developed across those formations, the stranded pool shrinks to
  5 (US) and 12 (Europe) Mt/yr
  with truck and rail, or 52 and
  39 with trucking only.
- **Planned wells change little.** Adding the draft and pending permits and planned projects in the
  Atlas to today's operating and permitted wells cuts the US pool from
  375 to 353 Mt/yr. Europe's
  falls from 283 to 275.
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

| Storage reference | Version | US $50 | US $66 | US $100 | Europe $50 | Europe $66 | Europe $100 |
|---|---|---|---|---|---|---|---|
| Existing wells | `no_biooil` | 439 | 375 | 167 | 364 | 283 | 95 |
| Existing wells | `with_biooil` | 147 | 88 | 44 | 364 | 283 | 95 |
| Existing wells | `with_biooil_and_htl` | 108 | 55 | 30 | 364 | 283 | 95 |
| Existing wells | `with_biooil_at_co2_stores` | 147 | 88 | 44 | 131 | 72 | 21 |
| Existing + planned wells | `no_biooil` | 428 | 353 | 151 | 364 | 275 | 64 |
| Existing + planned wells | `with_biooil` | 135 | 83 | 39 | 203 | 102 | 17 |
| Existing + planned wells | `with_biooil_and_htl` | 96 | 52 | 27 | 160 | 71 | 12 |
| Existing + planned wells | `with_biooil_at_co2_stores` | 135 | 83 | 39 | 122 | 71 | 12 |
| Geologic basins | `no_biooil` | 65 | 5 | 1 | 44 | 12 | 2 |
| Geologic basins | `with_biooil` | 12 | 1 | 0 | 8 | 3 | 2 |
| Geologic basins | `with_biooil_and_htl` | 6 | 1 | 0 | 4 | 2 | 2 |
| Geologic basins, truck only | `no_biooil` | 107 | 52 | 7 | 64 | 39 | 21 |
| Geologic basins, truck only | `with_biooil` | 26 | 10 | 1 | 25 | 10 | 4 |
| Geologic basins, truck only | `with_biooil_and_htl` | 16 | 6 | 1 | 19 | 8 | 3 |

### Which feedstocks ($66/t)

| Scope | Storage reference | Version | Dry residues | Residual MSW | Wet | Total | Dry residues, Mt dry matter |
|---|---|---|---|---|---|---|---|
| US | Existing wells | no bio-oil | 295.5 | 45.8 | 33.3 | 374.6 | 226.7 |
| US | Existing wells | with bio-oil | 8.9 | 45.8 | 33.3 | 88.0 | 6.2 |
| US | Existing + planned wells | no bio-oil | 277.4 | 44.2 | 31.1 | 352.8 | 213.3 |
| US | Existing + planned wells | with bio-oil | 7.9 | 44.2 | 31.1 | 83.2 | 5.5 |
| US | Geologic basins | no bio-oil | 4.2 | 0.4 | 0.1 | 4.7 | 3.0 |
| US | Geologic basins | with bio-oil | 0.6 | 0.4 | 0.1 | 1.1 | 0.5 |
| US | Geologic basins, truck only | no bio-oil | 43.3 | 4.8 | 4.0 | 52.2 | 33.9 |
| US | Geologic basins, truck only | with bio-oil | 1.6 | 4.8 | 4.0 | 10.4 | 1.1 |
| Europe | Existing wells | no bio-oil | 226.9 | 21.1 | 35.2 | 283.3 | 175.0 |
| Europe | Existing wells | with bio-oil | 226.9 | 21.1 | 35.2 | 283.3 | 175.0 |
| Europe | Existing + planned wells | no bio-oil | 220.4 | 20.1 | 34.5 | 275.0 | 169.9 |
| Europe | Existing + planned wells | with bio-oil | 47.8 | 20.1 | 34.5 | 102.5 | 36.9 |
| Europe | Geologic basins | no bio-oil | 10.7 | 0.7 | 0.8 | 12.2 | 7.7 |
| Europe | Geologic basins | with bio-oil | 1.3 | 0.7 | 0.8 | 2.8 | 1.0 |
| Europe | Geologic basins, truck only | no bio-oil | 33.8 | 2.5 | 2.7 | 38.9 | 24.2 |
| Europe | Geologic basins, truck only | with bio-oil | 5.2 | 2.5 | 2.7 | 10.3 | 3.8 |

## By US state ($66/t, Mt CO₂/yr)

| State | All gaseous | Existing + planned, no bio-oil | Existing + planned, with bio-oil | Existing wells, no bio-oil | Existing wells, with bio-oil | Basins, no bio-oil | Basins, with bio-oil | Basins truck-only, no bio-oil | Basins truck-only, with bio-oil |
|---|---|---|---|---|---|---|---|---|---|
| Iowa | 27.7 | 26.2 | 3.3 | 27.3 | 3.4 | 0.0 | 0.0 | 11.8 | 1.6 |
| California | 23.7 | 23.7 | 8.1 | 23.7 | 8.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| Minnesota | 22.8 | 22.8 | 2.6 | 22.8 | 2.6 | 0.0 | 0.0 | 12.3 | 1.8 |
| Georgia | 17.1 | 17.1 | 3.3 | 17.1 | 4.2 | 0.0 | 0.0 | 0.0 | 0.0 |
| North Carolina | 16.2 | 16.2 | 4.1 | 16.2 | 4.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| Wisconsin | 16.4 | 15.3 | 2.7 | 15.3 | 2.7 | 0.0 | 0.0 | 5.5 | 0.6 |
| Nebraska | 19.9 | 14.7 | 2.4 | 14.7 | 2.4 | 0.0 | 0.0 | 1.6 | 0.2 |
| Ohio | 16.1 | 14.0 | 2.7 | 14.0 | 2.7 | 0.0 | 0.0 | 0.0 | 0.0 |
| Washington | 13.7 | 13.7 | 2.0 | 13.7 | 2.0 | 0.0 | 0.0 | 2.2 | 0.1 |
| Oregon | 13.3 | 13.3 | 1.1 | 13.3 | 1.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| Florida | 12.5 | 12.4 | 4.7 | 12.5 | 4.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| Pennsylvania | 11.2 | 11.2 | 3.5 | 11.2 | 3.5 | 0.0 | 0.0 | 0.0 | 0.0 |
| Alabama | 11.5 | 10.8 | 1.7 | 11.5 | 1.9 | 0.0 | 0.0 | 0.0 | 0.0 |
| South Carolina | 10.8 | 10.8 | 2.0 | 10.8 | 2.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Arkansas | 10.9 | 9.4 | 1.3 | 10.6 | 1.3 | 0.0 | 0.0 | 0.0 | 0.0 |
| Virginia | 9.2 | 9.2 | 2.3 | 9.2 | 2.3 | 0.0 | 0.0 | 0.0 | 0.0 |
| New York | 8.6 | 8.6 | 4.2 | 8.6 | 4.2 | 0.0 | 0.0 | 0.1 | 0.1 |
| Tennessee | 8.3 | 8.3 | 2.0 | 8.3 | 2.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Missouri | 12.3 | 8.3 | 1.3 | 9.4 | 1.4 | 0.0 | 0.0 | 0.0 | 0.0 |
| Michigan | 13.6 | 7.9 | 2.1 | 7.9 | 2.1 | 0.0 | 0.0 | 0.8 | 0.0 |
| Mississippi | 11.9 | 7.3 | 0.8 | 11.9 | 1.4 | 0.0 | 0.0 | 0.0 | 0.0 |
| South Dakota | 6.6 | 6.3 | 1.0 | 6.3 | 1.0 | 0.0 | 0.0 | 0.3 | 0.1 |
| Idaho | 6.5 | 6.0 | 0.8 | 6.0 | 0.8 | 0.0 | 0.0 | 2.5 | 0.5 |
| Kentucky | 8.2 | 5.8 | 0.8 | 5.8 | 0.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| Montana | 6.6 | 5.8 | 0.6 | 5.8 | 0.6 | 0.0 | 0.0 | 0.0 | 0.0 |
| Maine | 5.0 | 5.0 | 5.0 | 5.0 | 5.0 | 1.9 | 0.1 | 5.0 | 0.5 |
| Colorado | 5.4 | 4.7 | 1.6 | 5.2 | 1.7 | 0.0 | 0.0 | 0.0 | 0.0 |
| Arizona | 4.6 | 4.6 | 1.7 | 4.6 | 1.7 | 0.0 | 0.0 | 1.5 | 0.8 |
| West Virginia | 3.8 | 3.8 | 0.5 | 3.8 | 0.5 | 0.0 | 0.0 | 0.0 | 0.0 |
| North Dakota | 8.3 | 3.0 | 0.1 | 3.0 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| Maryland | 2.7 | 2.7 | 1.4 | 2.7 | 1.4 | 0.0 | 0.0 | 0.0 | 0.0 |
| Alaska | 2.5 | 2.5 | 2.0 | 2.5 | 2.0 | 1.8 | 0.1 | 2.5 | 0.9 |
| New Jersey | 2.5 | 2.5 | 1.8 | 2.5 | 1.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| Massachusetts | 2.4 | 2.4 | 1.4 | 2.4 | 1.4 | 0.0 | 0.0 | 1.8 | 1.2 |
| Kansas | 14.6 | 2.0 | 0.2 | 2.0 | 0.2 | 0.0 | 0.0 | 0.0 | 0.0 |
| Utah | 2.8 | 1.9 | 0.4 | 1.9 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 |
| Vermont | 1.5 | 1.5 | 0.5 | 1.5 | 0.5 | 0.0 | 0.0 | 0.8 | 0.1 |
| Nevada | 1.4 | 1.4 | 0.6 | 1.4 | 0.6 | 0.0 | 0.0 | 0.9 | 0.4 |
| Indiana | 13.7 | 1.4 | 0.4 | 1.4 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 |
| New Mexico | 2.2 | 1.2 | 0.4 | 1.2 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 |
| New Hampshire | 1.1 | 1.1 | 0.6 | 1.1 | 0.6 | 0.0 | 0.0 | 1.1 | 0.3 |
| Hawaii | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| Texas | 29.8 | 0.9 | 0.4 | 5.5 | 1.8 | 0.0 | 0.0 | 0.0 | 0.0 |
| Wyoming | 1.7 | 0.9 | 0.1 | 1.3 | 0.3 | 0.0 | 0.0 | 0.0 | 0.0 |
| Oklahoma | 8.6 | 0.9 | 0.2 | 0.9 | 0.2 | 0.0 | 0.0 | 0.0 | 0.0 |
| Delaware | 0.7 | 0.7 | 0.3 | 0.7 | 0.3 | 0.0 | 0.0 | 0.0 | 0.0 |
| Connecticut | 0.7 | 0.7 | 0.7 | 0.7 | 0.7 | 0.0 | 0.0 | 0.1 | 0.1 |
| Illinois | 21.7 | 0.4 | 0.0 | 0.4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Rhode Island | 0.3 | 0.3 | 0.2 | 0.3 | 0.2 | 0.0 | 0.0 | 0.3 | 0.2 |
| District of Columbia | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| Louisiana | 9.3 | 0.0 | 0.0 | 7.7 | 1.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| **Total** | 484.1 | 352.8 | 83.2 | 374.6 | 88.0 | 4.7 | 1.1 | 52.2 | 10.4 |

## By European country ($66/t, Mt CO₂/yr)

| Country | All gaseous | Existing + planned, no bio-oil | Existing + planned, with bio-oil | Existing wells, no bio-oil | Existing wells, with bio-oil | Basins, no bio-oil | Basins, with bio-oil | Basins truck-only, no bio-oil | Basins truck-only, with bio-oil |
|---|---|---|---|---|---|---|---|---|---|
| France | 49.8 | 32.1 | 9.0 | 38.3 | 38.3 | 1.6 | 1.6 | 2.6 | 2.2 |
| Poland | 30.5 | 30.5 | 7.3 | 30.5 | 30.5 | 0.0 | 0.0 | 0.0 | 0.0 |
| Germany | 49.5 | 28.2 | 6.0 | 28.2 | 28.2 | 0.0 | 0.0 | 0.0 | 0.0 |
| Spain | 28.0 | 26.5 | 9.3 | 28.0 | 28.0 | 1.3 | 0.4 | 1.8 | 1.5 |
| Romania | 21.8 | 17.4 | 17.4 | 17.4 | 17.4 | 0.0 | 0.0 | 0.0 | 0.0 |
| Finland | 16.6 | 16.6 | 8.4 | 16.6 | 16.6 | 4.6 | 0.3 | 16.4 | 3.2 |
| Sweden | 18.6 | 14.4 | 5.5 | 14.4 | 14.4 | 3.5 | 0.1 | 10.9 | 1.3 |
| Czechia | 13.7 | 13.7 | 2.7 | 13.7 | 13.7 | 0.0 | 0.0 | 0.0 | 0.0 |
| Italy | 23.8 | 12.8 | 9.4 | 12.8 | 12.8 | 0.0 | 0.0 | 0.3 | 0.1 |
| Hungary | 11.0 | 11.0 | 3.6 | 11.0 | 11.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Bulgaria | 10.5 | 10.5 | 10.5 | 10.5 | 10.5 | 0.0 | 0.0 | 0.0 | 0.0 |
| Austria | 11.9 | 10.3 | 1.7 | 10.3 | 10.3 | 0.0 | 0.0 | 0.0 | 0.0 |
| Portugal | 10.1 | 9.6 | 1.9 | 10.1 | 10.1 | 0.5 | 0.1 | 0.5 | 0.5 |
| Slovakia | 8.0 | 8.0 | 1.4 | 8.0 | 8.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Lithuania | 7.7 | 7.7 | 1.1 | 7.7 | 7.7 | 0.0 | 0.0 | 0.0 | 0.0 |
| Latvia | 7.6 | 7.6 | 0.7 | 7.6 | 7.6 | 0.0 | 0.0 | 0.0 | 0.0 |
| Estonia | 5.5 | 5.5 | 0.4 | 5.5 | 5.5 | 0.0 | 0.0 | 0.1 | 0.0 |
| Greece | 9.3 | 3.5 | 3.5 | 3.5 | 3.5 | 0.2 | 0.0 | 3.1 | 0.8 |
| Norway | 8.4 | 3.2 | 0.6 | 3.2 | 3.2 | 0.1 | 0.0 | 2.6 | 0.3 |
| Croatia | 5.3 | 3.1 | 0.6 | 3.1 | 3.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| Denmark | 9.1 | 1.6 | 0.7 | 1.6 | 1.6 | 0.0 | 0.0 | 0.0 | 0.0 |
| Luxembourg | 0.5 | 0.5 | 0.1 | 0.5 | 0.5 | 0.0 | 0.0 | 0.0 | 0.0 |
| Cyprus | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.2 | 0.4 | 0.4 |
| Malta | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.0 | 0.0 | 0.1 | 0.1 |
| Belgium | 6.2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Ireland | 4.2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.2 | 0.1 |
| Netherlands | 8.4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Slovenia | 2.8 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| United Kingdom | 16.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| **Total** | 395.8 | 275.1 | 102.5 | 283.3 | 283.3 | 12.2 | 2.8 | 38.9 | 10.3 |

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

*Generated 2026-12-17 from Atlas commit 21859ee.*
