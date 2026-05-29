from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "messy_programme_records.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def parse_dates(series):
    parsed = pd.to_datetime(series, errors="coerce", dayfirst=False)
    missing = parsed.isna()
    parsed.loc[missing] = pd.to_datetime(series[missing], errors="coerce", dayfirst=True)
    return parsed

def main():
    raw = pd.read_csv(DATA)
    before_missing = raw.isna().mean().rename("before")

    df = raw.copy()
    df["client_name"] = df["client_name"].astype(str).str.strip().str.title()
    df["site"] = df["site"].astype(str).str.strip().str.title().replace({"": pd.NA, "Nan": pd.NA})
    df["service_type"] = df["service_type"].astype(str).str.strip().str.title().replace({"": pd.NA, "Nan": pd.NA})
    df["visit_date"] = parse_dates(df["visit_date"].astype(str))
    df["phone"] = df["phone"].astype(str).str.replace(r"\D", "", regex=True).str[-9:]
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df = df.drop_duplicates(subset=["client_name","site","visit_date","service_type","phone"])
    df = df[df["age"].between(15, 80) | df["age"].isna()]

    after_missing = df.isna().mean().rename("after")
    miss = pd.concat([before_missing, after_missing], axis=1).fillna(0)
    miss.to_csv(OUT / "missingness_before_after.csv")

    df.to_csv(OUT / "clean_programme_records.csv", index=False)

    audit = pd.DataFrame({
        "check": ["Raw rows", "Clean rows", "Rows removed", "Duplicate rows removed", "Records with missing visit date", "Records with missing site"],
        "value": [len(raw), len(df), len(raw)-len(df), raw.duplicated(subset=["client_name","site","visit_date","service_type","phone"]).sum(), df["visit_date"].isna().sum(), df["site"].isna().sum()]
    })
    audit.to_csv(OUT / "audit_log.csv", index=False)

    plt.figure(figsize=(9,5))
    x = range(len(miss.index))
    plt.bar([i-0.2 for i in x], miss["before"], width=0.4, label="Before")
    plt.bar([i+0.2 for i in x], miss["after"], width=0.4, label="After")
    plt.xticks(list(x), miss.index, rotation=45, ha="right")
    plt.title("Missingness Before and After Cleaning")
    plt.ylabel("Missing Share")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "missingness_before_after.png", dpi=160)
    plt.close()

    report = ["# Data Cleaning QA Report", "", "## Audit summary", ""]
    for _, row in audit.iterrows():
        report.append(f"- {row['check']}: {row['value']}")
    report.append("")
    report.append("The pipeline standardizes names, sites, dates, services and phone numbers. It removes duplicates and creates a clean dataset ready for reporting.")
    (OUT / "qa_report.md").write_text("\n".join(report), encoding="utf-8")

if __name__ == "__main__":
    main()
