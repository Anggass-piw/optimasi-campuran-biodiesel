"""Analisis sensitivitas biaya campuran terhadap batas minimum angka setana."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from blend_lp import solve_blend
from sni_constraints import check_blend

ROOT = Path(__file__).resolve().parents[1]


def run_sensitivity(cetane_levels=None, out=ROOT / "sensitivitas_biodiesel.png"):
    levels = cetane_levels or list(range(45, 63, 2))
    rows = []
    for c in levels:
        res = solve_blend(cetane_min=float(c))
        ok, issues = check_blend(res["properties"]) if res["status"] == "Optimal" else (False, ["tidak layak"])
        rows.append({"cetane_min": c, "status": res["status"], "cost_rp_per_kg": res["cost_rp_per_kg"],
                     "cetane_hasil": res["properties"].get("cetane_number"), "lolos_sni": ok,
                     "blend": res["blend"], "issues": issues})
    valid = [r for r in rows if r["status"] == "Optimal"]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot([r["cetane_min"] for r in valid], [r["cost_rp_per_kg"] for r in valid], "o-", color="#2e7d32", lw=2)
    ax.axvline(51, color="red", ls="--", lw=1.2, label="SNI minimum 51")
    ax.set_xlabel("Target minimum angka setana"); ax.set_ylabel("Biaya bahan baku (Rp/kg)")
    ax.set_title(f"Sensitivitas Biaya Campuran Biodiesel (SNI: {'lolos' if all(r['lolos_sni'] for r in valid) else 'cek'})")
    ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return rows, out


if __name__ == "__main__":
    rows, out = run_sensitivity()
    base = solve_blend()
    print("campuran optimal (SNI):", [(b["feedstock"], b["persen"]) for b in base["blend"]],
          "| biaya Rp", base["cost_rp_per_kg"], "/kg")
    print("properti:", base["properties"])
    for r in rows:
        print(f"  setana min {r['cetane_min']}: status={r['status']}, biaya={r['cost_rp_per_kg']}, lolos SNI={r['lolos_sni']}")
    print("grafik:", out)
