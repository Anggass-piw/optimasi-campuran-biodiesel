"""Optimasi campuran bahan baku biodiesel dengan Linear Programming (PuLP)."""
from pathlib import Path
import pandas as pd
import pulp
from sni_constraints import SNI

ROOT = Path(__file__).resolve().parents[1]
PROP_MAP = {"density_kg_m3": "density", "viscosity_cst": "viscosity", "cetane_number": "cetane",
            "sulfur_ppm": "sulfur_ppm", "cloud_point_c": "cloud_point_c", "water_pct": "water_pct", "acid_value": "acid_value"}


def load_feedstock(path=ROOT / "data/feedstock_props.csv"):
    return pd.read_csv(path)


def solve_blend(cetane_min=None, sulfur_max=None, viscosity_range=None, feedstock=None, total_fraction=1.0):
    df = load_feedstock() if feedstock is None else feedstock.copy()
    cetane_min = SNI["cetane_min"] if cetane_min is None else cetane_min
    sulfur_max = SNI["sulfur_max_ppm"] if sulfur_max is None else sulfur_max
    vmin, vmax = SNI["viscosity_cst"] if viscosity_range is None else viscosity_range
    prob = pulp.LpProblem("campuran_biodiesel", pulp.LpMinimize)
    x = {i: pulp.LpVariable(f"x_{i}", lowBound=0, upBound=1) for i in df.index}
    prob += pulp.lpSum(x[i] for i in df.index) == total_fraction
    prob += pulp.lpSum(df.loc[i, "cost_rp_per_kg"] * x[i] for i in df.index)
    base = {k: pulp.lpSum(df.loc[i, v] * x[i] for i in df.index) for k, v in PROP_MAP.items()}
    prob += base["cetane_number"] >= cetane_min
    prob += base["sulfur_ppm"] <= sulfur_max
    prob += base["viscosity_cst"] >= vmin
    prob += base["viscosity_cst"] <= vmax
    prob += base["density_kg_m3"] >= SNI["density_kg_m3"][0]
    prob += base["density_kg_m3"] <= SNI["density_kg_m3"][1]
    prob += base["cloud_point_c"] <= SNI["cloud_point_max_c"]
    prob += base["water_pct"] <= SNI["water_max_pct"]
    prob += base["acid_value"] <= SNI["acid_value_max"]
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    blend = [{"feedstock": df.loc[i, "feedstock"], "fraksi": round(pulp.value(x[i]) or 0.0, 4),
              "persen": round((pulp.value(x[i]) or 0.0) * 100, 2)} for i in df.index]
    blend = [b for b in blend if b["fraksi"] > 1e-4]
    props = {k: round(float(pulp.value(pulp.lpSum(df.loc[i, v] * x[i] for i in df.index)) or 0.0), 3) for k, v in PROP_MAP.items()}
    return {"status": pulp.LpStatus[prob.status], "blend": blend,
            "cost_rp_per_kg": round(float(pulp.value(prob.objective) or 0.0), 1), "properties": props,
            "cetane_min": cetane_min, "sulfur_max": sulfur_max}


if __name__ == "__main__":
    res = solve_blend()
    print("status:", res["status"], "| biaya (Rp/kg):", res["cost_rp_per_kg"])
    for b in res["blend"]:
        print(f"  {b['feedstock']}: {b['persen']}%")
    print("properti:", res["properties"])
