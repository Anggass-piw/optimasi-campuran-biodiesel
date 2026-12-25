"""Batasan mutu biodiesel sesuai SNI 7182:2015 (nilai contoh yang relevan)."""
SNI = {
    "density_kg_m3": (850.0, 890.0),     # 15 C
    "viscosity_cst": (2.3, 6.0),         # 40 C
    "cetane_min": 51.0,
    "sulfur_max_ppm": 50.0,
    "cloud_point_max_c": 18.0,
    "water_max_pct": 0.05,
    "acid_value_max": 0.5,               # mg KOH/g
}
CRITERIA = ["density_kg_m3", "viscosity_cst", "cetane_number", "sulfur_ppm", "cloud_point_c", "water_pct", "acid_value"]


def limits_summary():
    return {"SNI 7182:2015": SNI}


def check_blend(props):
    """props: dict properti campuran. Mengembalikan (lolos, daftar pelanggaran)."""
    issues = []
    d = props["density_kg_m3"]
    if not (SNI["density_kg_m3"][0] <= d <= SNI["density_kg_m3"][1]):
        issues.append(f"densitas {d:.1f} di luar 850-890")
    v = props["viscosity_cst"]
    if not (SNI["viscosity_cst"][0] <= v <= SNI["viscosity_cst"][1]):
        issues.append(f"viskositas {v:.2f} di luar 2.3-6.0")
    if props["cetane_number"] < SNI["cetane_min"]:
        issues.append(f"angka setana {props['cetane_number']:.1f} < 51")
    if props["sulfur_ppm"] > SNI["sulfur_max_ppm"]:
        issues.append(f"sulfur {props['sulfur_ppm']:.1f} > 50 ppm")
    if props["cloud_point_c"] > SNI["cloud_point_max_c"]:
        issues.append(f"cloud point {props['cloud_point_c']:.1f} > 18 C")
    if props["water_pct"] > SNI["water_max_pct"]:
        issues.append(f"kadar air {props['water_pct']:.3f}% > 0.05%")
    if props["acid_value"] > SNI["acid_value_max"]:
        issues.append(f"angka asam {props['acid_value']:.2f} > 0.5")
    return len(issues) == 0, issues


if __name__ == "__main__":
    ok, issues = check_blend({"density_kg_m3": 875, "viscosity_cst": 4.2, "cetane_number": 56, "sulfur_ppm": 15,
                              "cloud_point_c": 10, "water_pct": 0.02, "acid_value": 0.2})
    print("lolos SNI:", ok, issues)
