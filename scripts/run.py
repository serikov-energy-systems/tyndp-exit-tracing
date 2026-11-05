"""Write results/traced.csv and results/summary.json from data/."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import tracing

df = tracing.load(ROOT / "data")
s = tracing.summary(df)
out = ROOT / "results"
out.mkdir(exist_ok=True)
cols = ["inv", "Inv_First_year_present", "Inv_Last_year_present", "Inv_last_reported_commissioning_year",
        "Inv_Substation_From_Final", "Inv_Substation_To_Final", "outcome", "confidence", "registry", "name", "km", "progress", "first_full", "note"]
df.sort_values("inv")[cols].to_csv(out / "traced.csv", index=False, encoding="utf8")
(out / "summary.json").write_text(json.dumps(s, indent=2), encoding="utf8")
print(json.dumps(s, indent=1))
