import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import tracing


def test_mapping_covers_panel_and_registry():
    df = tracing.load(ROOT / "data")
    assert df["inv"].is_unique
    assert df["outcome"].isin(tracing.OUTCOMES).all()
    traced = df[df["outcome"].isin(["operating", "advanced", "permitting", "removed"])]
    assert traced["registry"].notna().all()
    assert df[df["outcome"].isin(["no_match", "offshore_not_traced", "not_german"])]["registry"].isna().all()


def test_summary_adds_up():
    s = tracing.summary(tracing.load(ROOT / "data"))
    assert sum(s["by_outcome"].values()) == s["investments"]
    assert s["alive_in_national_process"] + s["by_outcome"]["removed"] + s["by_outcome"]["no_match"] == s["onshore_traced"]


def test_known_cases():
    df = tracing.load(ROOT / "data").set_index("inv")
    assert df.loc[157, "registry"] == "enlag_6" and df.loc[157, "outcome"] == "operating"
    assert df.loc[940, "registry"] == "bbplg_37" and df.loc[940, "outcome"] == "removed"


def test_same_line_pairs_are_symmetric_in_the_notes():
    s = tracing.summary(tracing.load(ROOT / "data"))
    assert [157, 1686] in s["same_line_pairs"]
    assert all(len(p) == 2 for p in s["same_line_pairs"])


def test_mismatch_fails(tmp_path):
    for f in ("de_cancelled.csv", "registry.csv"):
        (tmp_path / f).write_bytes((ROOT / "data" / f).read_bytes())
    m = pd.read_csv(ROOT / "data" / "mapping.csv").iloc[1:]
    m.to_csv(tmp_path / "mapping.csv", index=False)
    with pytest.raises(ValueError):
        tracing.load(tmp_path)
