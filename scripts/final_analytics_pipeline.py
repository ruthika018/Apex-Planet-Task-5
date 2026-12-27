from pathlib import Path
import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "raw" / "final_dataset.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def run_pipeline():
    print("Starting Final Analytics Pipeline...")

    # 1. Extract data
    if not INPUT_FILE.exists():
        print("Dataset not found:", INPUT_FILE)
        print("Add final_dataset.csv to the data/raw folder.")
        return

    df = pd.read_csv(INPUT_FILE)
    print("Dataset loaded successfully.")

    # 2. Clean data
    df = df.drop_duplicates()

    for column in df.select_dtypes(include="number").columns:
        df[column] = df[column].fillna(df[column].median())

    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].fillna("Unknown")

    # 3. Calculate KPIs
    kpis = {
        "total_records": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_records": int(df.duplicated().sum())
    }

    if "sales" in df.columns:
        kpis["total_sales"] = df["sales"].sum()
        kpis["average_sales"] = df["sales"].mean()

    if "quantity" in df.columns:
        kpis["total_quantity"] = df["quantity"].sum()

    # 4. Export cleaned data
    df.to_csv(OUTPUT_DIR / "final_cleaned_data.csv", index=False)

    # 5. Export KPI report
    pd.DataFrame(
        list(kpis.items()),
        columns=["KPI", "Value"]
    ).to_csv(OUTPUT_DIR / "final_kpi_report.csv", index=False)

    print("Pipeline completed successfully.")
    print("Output files saved in:", OUTPUT_DIR)


if __name__ == "__main__":
    run_pipeline()
