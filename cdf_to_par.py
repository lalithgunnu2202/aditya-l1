import cdflib
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# ==========================================
# CONFIGURATION
# ==========================================

# Minimum valid 5-second samples required
# in a 5-minute interval.
# 5 minutes normally contains approximately 60 samples.
MIN_VALID_SAMPLES = 12

EPOCH_VARIABLE = "epoch_for_cdf_mod"

VARIABLES = [
    "proton_density",
    "proton_bulk_speed",
    "proton_thermal",
    "alpha_density",
    "alpha_bulk_speed",
    "alpha_thermal",
    "proton_yvelocity",
    "proton_zvelocity"
]


# ==========================================
# READ ONE CDF FILE
# ==========================================

def read_cdf(file_path):

    print(f"Reading: {file_path.name}")

    cdf = cdflib.CDF(str(file_path))

    # Read timestamps
    epoch = cdf.varget(EPOCH_VARIABLE)

    times = pd.to_datetime(
        cdflib.cdfepoch.to_datetime(epoch),
        utc=True
    )

    data = {
        "time": times
    }

    # Read plasma variables
    for var in VARIABLES:

        try:
            values = np.asarray(
                cdf.varget(var),
                dtype=float
            ).squeeze()

            if values.ndim != 1 or len(values) != len(times):
                print(f"Skipping incompatible variable: {var}")
                continue

            # Identify CDF fill value from metadata
            try:
                attrs = cdf.varattsget(var)
                fill_value = attrs.get("FILLVAL")

                if fill_value is not None:
                    fill_value = float(
                        np.asarray(fill_value).squeeze()
                    )
                    values[values == fill_value] = np.nan

            except Exception:
                pass

            # Additional protection against fill values
            values[values <= -1e30] = np.nan

            data[var] = values

        except Exception:
            print(f"Variable unavailable: {var}")

    return pd.DataFrame(data)


# ==========================================
# FIND INPUT FILES
# ==========================================

input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")

if input_path.is_file():
    files = [input_path]

elif input_path.is_dir():
    files = sorted(input_path.glob("*.cdf"))

else:
    raise FileNotFoundError(f"Input not found: {input_path}")

if not files:
    raise FileNotFoundError("No CDF files found.")


# ==========================================
# COMBINE ALL CDF FILES
# ==========================================

frames = []

for file in files:

    try:
        df = read_cdf(file)
        frames.append(df)

    except Exception as error:
        print(f"Error reading {file.name}: {error}")

if not frames:
    raise RuntimeError("No CDF files could be read.")

combined = pd.concat(
    frames,
    ignore_index=True,
    sort=False
)

combined = combined.sort_values("time")

# Remove duplicate timestamps
combined = combined.drop_duplicates(
    subset="time",
    keep="first"
)

combined = combined.set_index("time")


# ==========================================
# RESAMPLE INTO 5-MINUTE INTERVALS
# ==========================================

# Count original records in each interval
result = combined.resample(
    "5min",
    origin="start_day"
).size().to_frame("total_records")

for var in VARIABLES:

    if var not in combined.columns:
        continue

    grouped = combined[var].resample(
        "5min",
        origin="start_day"
    )

    median_values = grouped.median()
    valid_counts = grouped.count()

    # Keep medians only when enough valid
    # measurements are available.
    median_values[valid_counts < MIN_VALID_SAMPLES] = np.nan

    result[f"{var}_median"] = median_values
    result[f"{var}_valid_count"] = valid_counts

# Remove intervals with no original records
result = result[result["total_records"] > 0]

# Add UTC timestamp as a normal column
result.index.name = "time_utc"
result = result.reset_index()


# ==========================================
# SAVE OUTPUT
# ==========================================

output_file = input_path.parent / "SWIS_BLK_5min.csv"

result.to_csv(
    output_file,
    index=False
)

print("\n================================")
print("PROCESSING COMPLETED")
print("================================")

print("Input CDF files:", len(files))
print("Output rows:", len(result))
print("Start time:", result["time_utc"].min())
print("End time:", result["time_utc"].max())
print("Output file:", output_file)

print("\nFirst 10 rows:")
print(result.head(10).to_string(index=False))