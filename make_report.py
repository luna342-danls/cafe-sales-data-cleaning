import pandas as pd

raw = pd.read_csv("data/dirty_cafe_sales.csv")
clean = pd.read_csv("data/cleaned_cafe_sales.csv")

raw_missing = raw.isna() | raw.apply(lambda s: s.str.strip().isin(["ERROR", "UNKNOWN", ""]))
clean_missing = clean.isna() | clean.isin(["Unknown"])

report = pd.DataFrame({
    "missing_or_invalid_before": raw_missing.sum(),
    "missing_after": clean_missing.sum(),
})
report["fixed"] = report["missing_or_invalid_before"] - report["missing_after"]
report["pct_missing_before"] = (report["missing_or_invalid_before"] / len(raw) * 100).round(1)
report["pct_missing_after"] = (report["missing_after"] / len(raw) * 100).round(1)

print(report)
report.index.name = "column"
report.to_csv("data_quality_report.csv")