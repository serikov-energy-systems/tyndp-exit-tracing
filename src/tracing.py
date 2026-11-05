"""What happened to German transmission investments coded as cancelled in a TYNDP panel?

Joins the investments with a hand-coded mapping to the German regulator's registry and counts outcomes.
A wrong or missing mapping fails loudly, so the table cannot drift from the panel.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

OUTCOMES = ["operating", "advanced", "permitting", "removed", "no_match", "offshore_not_traced", "not_german"]
# Comparable with the panel's reading of "cancelled": was the line given up in the national process?
ONSHORE_TRACED = ["operating", "advanced", "permitting", "removed", "no_match"]


def load(data: Path) -> pd.DataFrame:
    panel = pd.read_csv(data / "de_cancelled.csv").drop_duplicates("Inv_index")
    mapping = pd.read_csv(data / "mapping.csv", dtype={"registry": str})
    registry = pd.read_csv(data / "registry.csv")
    if set(panel["Inv_index"]) != set(mapping["inv"]):
        raise ValueError("mapping and panel disagree: " + str(set(panel["Inv_index"]) ^ set(mapping["inv"])))
    if not set(mapping["outcome"]) <= set(OUTCOMES):
        raise ValueError("unknown outcome")
    missing = set(mapping["registry"].dropna()) - set(registry["id"])
    if missing:
        raise ValueError(f"registry ids missing: {missing}")
    df = panel.merge(mapping, left_on="Inv_index", right_on="inv", validate="one_to_one")
    return df.merge(registry[["id", "name", "km", "progress", "first_full"]], left_on="registry", right_on="id", how="left")


def same_line_groups(df: pd.DataFrame) -> list[list[int]]:
    """Investment ids in the panel that the mapping notes as the same physical line."""
    groups = []
    for _, r in df.iterrows():
        note = str(r["note"])
        if "ame line as" in note:
            other = int(note.split("ame line as ")[1].split()[0])
            pair = sorted([int(r["inv"]), other])
            if pair not in groups:
                groups.append(pair)
    return groups


def summary(df: pd.DataFrame) -> dict:
    c = df["outcome"].value_counts().reindex(OUTCOMES, fill_value=0).astype(int).to_dict()
    n_onshore = sum(c[k] for k in ONSHORE_TRACED)
    still_alive = c["operating"] + c["advanced"] + c["permitting"]
    return {
        "investments": int(len(df)),
        "by_outcome": c,
        "onshore_traced": n_onshore,
        "alive_in_national_process": still_alive,
        "alive_share_of_onshore": round(still_alive / n_onshore, 3),
        "operating_or_advanced_share_of_onshore": round((c["operating"] + c["advanced"]) / n_onshore, 3),
        "removed_or_no_match_share_of_onshore": round((c["removed"] + c["no_match"]) / n_onshore, 3),
        "low_or_medium_confidence": int(df["confidence"].isin(["low", "medium"]).sum()),
        "alive_high_confidence_only": int(df[df["outcome"].isin(["operating", "advanced", "permitting"]) & (df["confidence"] == "high")].shape[0]),
        "same_line_pairs": same_line_groups(df),
    }
