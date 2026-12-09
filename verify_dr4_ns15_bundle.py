"""Standalone zero-dependency verifier for AS-006 (Gaia DR4 15 Dormant NS Catalog)."""
import csv, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
REQ = [
    "README.md", "LICENSE", "CITATION.cff", ".zenodo.json",
    "dr4_dormant_ns_catalog_15.json", "dr4_dormant_ns_catalog_15.csv",
    "dr4_spurious_signal_bh_ns_benchmarks.csv",
    "fig1_dr4_dormant_ns_amrf_and_cmd.png",
    "fig2_dr4_ns15_multiwavelength_and_referee_shield.png",
    "fig2_dr4_ns15_multiwavelength_and_referee_shield.pdf",
]
FORBIDDEN = ["H:\\Projects", "C:\\Users", "/opt/zkgolf", "AstroCore", "AstroGuard", "Shovel", "#84B", "#86E", "\u2014"]

errors = []
checks = 0

def check(cond, msg):
    global checks
    if cond:
        checks += 1
        print(f"[PASS] {msg}")
    else:
        errors.append(msg)
        print(f"[FAIL] {msg}")

for fn in REQ:
    p = HERE / fn
    check(p.is_file() and p.stat().st_size > 0, f"Required file present: {fn}")

indiv = sorted((HERE / "individual_dossiers").glob("*.json"))
check(len(indiv) == 15, f"15 individual JSON dossiers present (got {len(indiv)})")

data = json.loads((HERE / "dr4_dormant_ns_catalog_15.json").read_text(encoding="utf-8"))
cands = data["candidates"]
check(len(cands) == 15, f"JSON contains 15 candidates (got {len(cands)})")
rows = list(csv.DictReader((HERE / "dr4_dormant_ns_catalog_15.csv").open(encoding="utf-8")))
check(len(rows) == 15, f"CSV contains 15 rows (got {len(rows)})")

heavy = [c for c in cands if c["companion_mass_dr4_zp_msun"] >= 2.0]
canon = [c for c in cands if c["companion_mass_dr4_zp_msun"] < 2.0]
check(len(heavy) == 3 and len(canon) == 12, f"Mass split exact: 3 heavy/mass-gap + 12 canonical NS")

check(all(c["multi_wavelength_audit"]["xray_detections_20arcsec"] == 0 and c["multi_wavelength_audit"]["radio_detections"] == 0 for c in cands), "0/15 X-ray and 0/15 radio detections verified")
check(all(c["multi_wavelength_audit"]["wise_w1_minus_w2"] <= 0.025 for c in cands), "15/15 clean stellar WISE W1-W2 <= +0.025 verified")
check(sum(1 for c in cands if c["multi_wavelength_audit"]["in_dr4_rvs_two_body_orbit"]) == 1, "1/15 independent Gaia DR4 rvs_two_body_orbit match verified (J1414-3447)")
check(sum(1 for c in cands if c["dr3_to_dr4_id_changed"]) == 10, "10/15 DR3->DR4 source_id re-index count verified")

bm = list(csv.DictReader((HERE / "dr4_spurious_signal_bh_ns_benchmarks.csv").open(encoding="utf-8")))
bhs = [r for r in bm if r["benchmark"].startswith("Gaia_BH")]
check(len(bhs) == 3 and all(float(r["astro_scanangle_sig35"]) >= 3.6 for r in bhs), "3/3 published Gaia BH1/BH2/BH3 exceed 3.6 sigma in spurious_signal")

hits = []
for f in [q for q in HERE.rglob("*") if ".git" not in q.parts]:
    if f.is_file() and f.suffix.lower() in (".md", ".json", ".csv", ".cff", ".py") and f.name != pathlib.Path(__file__).name:
        txt = f.read_text(encoding="utf-8")
        for bad in FORBIDDEN:
            if bad in txt:
                hits.append((f.name, bad))
check(len(hits) == 0, f"Public path & codename hygiene scan (hits={hits})")

total_mb = sum(f.stat().st_size for f in [q for q in HERE.rglob("*") if ".git" not in q.parts] if f.is_file()) / (1024 * 1024)
check(total_mb < 5.0, f"Bundle size < 5 MB ({total_mb:.2f} MB)")

print(f"Checks passed: {checks} | Errors: {len(errors)}")
print(f"OVERALL_PASS: {len(errors) == 0} | Errors: {len(errors)}")
sys.exit(0 if not errors else 1)
