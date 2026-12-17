#!/usr/bin/env python3
"""
Re-run the Atlas transport routing (scripts/us/build_us_transport.py, scripts/eu/build_eu_transport.py)
with two destination rules, writing to analysis/awl/results/stranded/transport/ (the Atlas's own
data/processed/transport_*.json are NOT touched):

  existing            cheapest OPERATIONAL or ISSUED (US) / operational or under-construction (EU) store
  existing_planned    cheapest store of ANY status: also draft and pending Class VI applications (US),
                      planned EU projects, and prospective salt caverns (bio-oil only)

The Atlas default is a hybrid of the two (an operating/issued store is preferred whenever it is within
$100/t, even if a planned one is cheaper), which is why this side analysis builds its own variants.
Same graph, mode costs and payload densities as the Atlas; only the destination choice differs.
Run with python3.13 from anywhere.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import transport_common as tc  # noqa: E402

OUT = os.path.join(HERE, "results", "stranded", "transport")
_orig = tc.TransportGraph.least_cost_to_well


def _firm_only(self, pos):
    res = _orig(self, pos)
    for grp in res.values():
        grp["draft"] = grp["pending"] = None
    return res


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    os.makedirs(OUT, exist_ok=True)
    for scope, path in (("us", os.path.join(ROOT, "scripts", "us", "build_us_transport.py")),
                        ("eu", os.path.join(ROOT, "scripts", "eu", "build_eu_transport.py"))):
        for variant, patch in (("existing", True), ("existing_planned", False)):
            tc.TransportGraph.least_cost_to_well = _firm_only if patch else _orig
            m = _load(path, f"build_{scope}_transport_{variant}")
            m.CAP = 0.0          # with cap 0 build_records' fallback picks the cheapest remaining tier
            m.OUT = os.path.join(OUT, f"transport_{scope}_{variant}.json")
            print(f"\n=== {scope} / {variant} ===")
            try:
                m.main()
            except TypeError as e:
                # the Atlas script's summary print sorts slurry costs; with no injection site of the
                # allowed tiers (EU existing: every salt cavern is still prospective) they are None.
                # The output file is written before that print, so check it and carry on.
                assert os.path.exists(m.OUT), e
                print(f"  (summary print skipped: {e}; records written)")
    tc.TransportGraph.least_cost_to_well = _orig


if __name__ == "__main__":
    main()
