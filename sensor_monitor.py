from pathlib import Path
import argparse
import pandas as pd
import numpy as np

REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSOR_CONFIG = {
    "voltage": {"unit": "V", "min": 0, "max": 100},
    "current": {"unit": "A", "min": 0, "max": 100},
    "temperature": {"unit": "°C", "min": -40, "max": 125},
}
ALLOWED_STATUS = {"open", "pending", "closed"}

def validate_and_prepare(df):
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    if df.empty:
        raise ValueError("Input contains no data records.")
    if df[REQUIRED].isnull().any().any():
        cols = df[REQUIRED].columns[df[REQUIRED].isnull().any()].tolist()
        raise ValueError("Missing values found in required field(s): " + ", ".join(cols))

    out = df.copy()
    out["sensor"] = out["sensor"].astype(str).str.strip().str.lower()
    out["status"] = out["status"].astype(str).str.strip().str.lower()

    for idx, row in out.iterrows():
        row_num = idx + 2  # CSV header is line 1
        sensor = row["sensor"]
        if sensor not in SENSOR_CONFIG:
            raise ValueError(f"Row {row_num}: unsupported sensor '{sensor}'.")
        if row["status"] not in ALLOWED_STATUS:
            raise ValueError(f"Row {row_num}: unsupported status '{row['status']}'.")
        try:
            pd.to_datetime(row["timestamp"], utc=True, errors="raise")
        except Exception:
            raise ValueError(f"Row {row_num}: invalid ISO timestamp.")
        for field in ("value", "threshold"):
            try:
                number = float(row[field])
            except (TypeError, ValueError):
                raise ValueError(f"Row {row_num}: '{field}' must be numeric.")
            if not np.isfinite(number):
                raise ValueError(f"Row {row_num}: '{field}' must be finite.")
            cfg = SENSOR_CONFIG[sensor]
            if not cfg["min"] <= number <= cfg["max"]:
                raise ValueError(
                    f"Row {row_num}: '{field}'={number} is outside the assumed "
                    f"{sensor} range [{cfg['min']}, {cfg['max']}] {cfg['unit']}."
                )
            out.at[idx, field] = number

    out["unit"] = out["sensor"].map({k: v["unit"] for k, v in SENSOR_CONFIG.items()})
    out["threshold_exceeded"] = out["value"].astype(float) > out["threshold"].astype(float)
    return out

def main():
    parser = argparse.ArgumentParser(description="Validate simulated sensor input and create output CSV.")
    parser.add_argument("--input", default="practice-data.csv")
    parser.add_argument("--output", default="working-output.csv")
    args = parser.parse_args()
    try:
        source = pd.read_csv(args.input)
        result = validate_and_prepare(source)
        result.to_csv(args.output, index=False)
        print(f"SUCCESS: validated {len(result)} records; wrote {args.output}")
    except Exception as exc:
        print(f"ERROR: {exc}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
