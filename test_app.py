import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from analysis import METER, MONTH, USE, VENDOR, build_prompt, load, meter_summary, monthly_use

READINGS = pd.DataFrame(
    {
        METER: ["A", "A", "A", "B"],
        VENDOR: ["City"] * 4,
        MONTH: ["2020-02", "2020-01", "2020-01", "2020-01"],
        USE: [30, 5, 5, 0],
    }
)


def test_monthly_use_is_summed_and_sorted():
    assert monthly_use(READINGS, "A").to_dict() == {"2020-01": 10, "2020-02": 30}


def test_meter_summary():
    summary = meter_summary(READINGS)
    assert summary.loc["A", ["Months", "Total", "Average"]].tolist() == [2, 40, 20]
    assert pd.isna(summary.loc["B", "Variation"])


def test_prompt_contains_the_readings():
    assert "2020-02: 30 HCF" in build_prompt("A", monthly_use(READINGS, "A"))


def test_missing_columns(tmp_path):
    file = tmp_path / "bad.xlsx"
    pd.DataFrame({"a": [1]}).to_excel(file, index=False)
    with pytest.raises(ValueError, match=METER):
        load(file)


def test_app_runs_on_sample_data(monkeypatch):
    monkeypatch.setattr("llm.ask", lambda prompt: "Check for leaks.")
    app = AppTest.from_file("app.py", default_timeout=60).run()
    app.button[0].click().run()
    assert not app.exception and not app.error
    assert app.markdown[-1].value == "Check for leaks."
