# Electric Vehicle Trends

An interactive dashboard about which electric vehicles (EVs) people own today. It is a case study of
304,884 EVs registered in Washington State, USA (November 2026).

- **Live dashboard:** https://ev-trends-dashboard.streamlit.app/
- **Code:** https://github.com/Hassan-Gharshin26/ev-trends-dashboard

If the live dashboard is asleep, click the button on the page to wake it up.

- **BEV:** battery electric vehicle, runs only on a battery
- **PHEV:** plug-in hybrid electric vehicle, has a battery and a petrol engine

## Dataset

- **Name:** Electric Vehicle Population Data
- **Source:** Washington State Department of Licensing, https://data.wa.gov/d/f6w7-q2d2
- **License:** Open Database License (ODbL) 1.0, http://opendatacommons.org/licenses/odbl/1.0/
- **File:** `data/Electric_Vehicle_Population_Data_20261229.csv` (original name, 305,661 rows, 16 columns)
- **Period:** vehicles registered as of 30 November 2026

## How to install

Tested with Python 3.14 on Windows. Open a terminal in this folder and run:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

On Mac or Linux, use `source venv/bin/activate` for the second line.

## How to run

```
streamlit run app.py
```

The dashboard opens in the browser, usually at http://localhost:8501.

## What the dashboard has

- **5 KPI cards:** vehicles, BEV share, median PHEV range, longest recorded range, most common brand
- **6 filters linked to every chart:** model year range, vehicle type, electric range, brands, model search, reset
- **10 charts:** pie, count, line, area, histogram, violin, box, scatter, bar, heatmap

The dataset has no date column, so model year is used for the line chart, the area chart and the time filter.

## Data cleaning

1. Renamed the columns to short, lowercase names.
2. Kept only vehicles registered in Washington (777 rows removed).
3. Marked electric ranges of 0 as missing. The source writes 0 when a range was not researched, so filling
   them with an average would be made-up data.
4. Shortened the vehicle types to BEV and PHEV.
5. Split the location text into longitude and latitude.
6. Removed ID and code columns that the dashboard does not use.

## Main insights

1. **Range:** The longest recorded ranges belong to 2020 models, led by the Tesla Model S at 337 miles.
2. **Brand:** Tesla is the most popular, with about 41% of all EVs.
3. **Counties:** King County leads with about 48% of registered EVs. Snohomish County is second with about 13%.
4. **King County:** It has 48% of the EVs but only 30% of the state's people. This may be because of higher
   incomes: the median household earns $124,746, compared with $98,141 statewide.
5. **BEV or PHEV:** BEVs are far more common, at 81% against 19%.

## Limits of the data

- 66% of vehicles have no recorded electric range, and almost all of them are BEVs. Most BEV ranges after
  model year 2020 were not recorded, so newer BEVs are missing from the range charts.
- The data shows vehicles that are registered now, not yearly sales.
- It covers Washington State only, so the results may not match other places.

## Project structure

```
dashboard_project/
|-- .streamlit/config.toml    page colours
|-- data/                     original dataset
|-- notebooks/analysis.ipynb  exploration and cleaning
|-- app.py                    dashboard page
|-- charts.py                 chart functions
|-- filters.py                loading, cleaning and filtering
|-- requirements.txt          Python packages
|-- README.md
```

## Future work

Compare EV registrations over time with petrol prices, using a dataset that has registration dates.

## Other sources

- Population: Washington Office of Financial Management, April 1, 2026 estimates, https://ofm.wa.gov
- Household income: US Census Bureau QuickFacts, 2020-2024, https://www.census.gov/quickfacts
