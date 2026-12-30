import numpy as np
import pandas as pd


def load_data(path):
    """Read the CSV file and return it as a table."""
    return pd.read_csv(path)


def clean_data(df):
    """Clean the raw EV data and return a new table."""
    clean = df.copy()

    # Short, lowercase column names
    clean = clean.rename(columns={
        "VIN (1-10)": "vin",
        "County": "county",
        "City": "city",
        "State": "state",
        "Postal Code": "postal_code",
        "Model Year": "model_year",
        "Make": "make",
        "Model": "model",
        "Electric Vehicle Type": "ev_type",
        "Clean Alternative Fuel Vehicle (CAFV) Eligibility": "cafv",
        "Electric Range": "electric_range",
        "Legislative District": "legislative_district",
        "DOL Vehicle ID": "vehicle_id",
        "Vehicle Location": "location",
        "Electric Utility": "utility",
        "2020 GEOID": "geoid",
    })

    # Keep only vehicles registered in Washington
    clean = clean[clean["state"] == "WA"].copy()

    # A range of 0 means "not recorded", so mark it as missing
    clean["electric_range"] = clean["electric_range"].replace(0, np.nan)

    # Shorter vehicle type names
    clean["ev_type"] = clean["ev_type"].replace({
        "Battery Electric Vehicle (BEV)": "BEV",
        "Plug-in Hybrid Electric Vehicle (PHEV)": "PHEV",
    })

    # Split "POINT (lon lat)" into two number columns
    clean[["longitude", "latitude"]] = (
        clean["location"].str.extract(r"POINT \((\S+) (\S+)\)").astype(float)
    )

    # Remove IDs and codes that the dashboard does not use
    clean = clean.drop(columns=[
        "vin", "state", "postal_code", "legislative_district",
        "vehicle_id", "location", "geoid",
    ])

    return clean

def apply_filters(df, years=None, ev_type="All", range_limits=None, makes=None, search=""):
    """Return only the rows that match every chosen filter."""
    result = df

    # Year range, e.g. (2020, 2024)
    if years:
        result = result[result["model_year"].between(years[0], years[1])]

    # Vehicle type dropdown
    if ev_type != "All":
        result = result[result["ev_type"] == ev_type]

    # Electric range slider
    if range_limits:
        result = result[result["electric_range"].between(range_limits[0], range_limits[1])]

    # Makes multi-select
    if makes:
        result = result[result["make"].isin(makes)]

    # Text search in the model name
    if search:
        result = result[result["model"].str.contains(search, case=False, na=False, regex=False)]

    return result

if __name__ == "__main__":
    data = clean_data(load_data("data/Electric_Vehicle_Population_Data_20261229.csv"))
    print(data.shape)
    print(len(apply_filters(data, ev_type="PHEV", makes=["KIA", "BMW"])))