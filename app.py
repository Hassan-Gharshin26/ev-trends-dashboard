import io

import matplotlib.pyplot as plt
import streamlit as st

import charts
from filters import apply_filters, clean_data, load_data

DATA_PATH = "data/Electric_Vehicle_Population_Data_20261229.csv"

st.set_page_config(page_title="Electric Vehicle Trends", layout="wide")


@st.cache_data
def get_data():
    """Load and clean the data once, then reuse it."""
    return clean_data(load_data(DATA_PATH))


df = get_data()

st.title("Electric Vehicle Trends")
st.caption(f"A case study of {len(df):,} EVs registered in Washington State (November 2026)")

# ---------- About this data ----------
missing_ranges = df["electric_range"].isna().sum()

with st.expander("About this data: source, time period and missing values"):
    st.markdown(f"""
- **Source:** [Electric Vehicle Population Data](https://data.wa.gov/d/f6w7-q2d2), Washington State
  Department of Licensing, under the Open Database License (ODbL) 1.0.
- **Time period:** vehicles registered as of 30 November 2026, with model years
  {df["model_year"].min()} to {df["model_year"].max()}.
- **What is counted:** vehicles that are registered now. These are not yearly sales, and the
  model year is not the date a vehicle was registered.
- **Missing ranges:** {missing_ranges:,} of {len(df):,} vehicles ({missing_ranges / len(df):.0%}) have no
  recorded electric range, and almost all of them are BEVs. The source writes 0 when a range has not been
  researched. These were marked as missing, not guessed, and are left out of the range charts only.
- **Area:** only vehicles registered in Washington are included, so the results may not match other places.
- **Population figures:** Washington Office of Financial Management, April 2026 estimates.
""")

# ---------- Filters ----------
full_years = (int(df["model_year"].min()), int(df["model_year"].max()))
full_range = (int(df["electric_range"].min()), int(df["electric_range"].max()))

DEFAULTS = {
    "years": full_years,
    "ev_type": "All",
    "range_limits": full_range,
    "makes": [],
    "search": "",
}
for key, value in DEFAULTS.items():
    st.session_state.setdefault(key, value)


def reset_filters():
    """Put every filter back to its default."""
    for key, value in DEFAULTS.items():
        st.session_state[key] = value


st.sidebar.header("Filters")
years = st.sidebar.slider("Model year", *full_years, key="years")
ev_type = st.sidebar.selectbox("Vehicle type", ["All", "BEV", "PHEV"], key="ev_type")
range_limits = st.sidebar.slider("Electric range (miles)", *full_range, key="range_limits")
makes = st.sidebar.multiselect("Brands", sorted(df["make"].unique()), key="makes")
search = st.sidebar.text_input("Search model name", key="search")
st.sidebar.button("Reset filters", on_click=reset_filters)

# Unknown ranges stay in unless the range slider has been moved
if range_limits == full_range:
    range_limits = None

filtered_df = apply_filters(df, years, ev_type, range_limits, makes, search)

if filtered_df.empty:
    st.warning("No vehicles match these filters. Try changing or resetting them.")
    st.stop()

# ---------- KPI cards ----------
phev_range = filtered_df.loc[filtered_df["ev_type"] == "PHEV", "electric_range"].median()
longest_range = filtered_df["electric_range"].max()


def miles(value):
    """Write a range as text, or N/A when it is unknown."""
    return f"{value:.0f} miles" if value > 0 else "N/A"


col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Vehicles", f"{len(filtered_df):,}")
col2.metric("BEV share", f"{(filtered_df['ev_type'] == 'BEV').mean():.0%}")
col3.metric("Median PHEV range", miles(phev_range))
col4.metric("Longest recorded range", miles(longest_range))
col5.metric("Most common brand", filtered_df["make"].mode()[0])

# ---------- Charts ----------
def show(column, fig):
    """Show a chart as a fixed-size picture, then close it to free memory."""
    fig.tight_layout()
    picture = io.BytesIO()
    fig.savefig(picture, format="png", dpi=200)
    column.image(picture, width="stretch")
    plt.close(fig)


st.header("What people drive")
left, right = st.columns(2)
show(left, charts.type_pie_chart(filtered_df))
show(right, charts.make_count_chart(filtered_df))

st.header("Growth by model year")
left, right = st.columns(2)
show(left, charts.yearly_line_chart(filtered_df))
left.caption("2027 models have only just started coming out, so their count is still low.")
show(right, charts.cumulative_area_chart(filtered_df))
right.caption("This adds up vehicles that are still registered now. It does not show yearly sales.")

st.header("How far they go")
known_ranges = filtered_df["electric_range"].notna().sum()
st.caption(
    f"These 4 charts use the {known_ranges:,} of {len(filtered_df):,} selected vehicles "
    f"({known_ranges / len(filtered_df):.0%}) that have a recorded range. "
    "Most BEV ranges after model year 2020 were not recorded, so newer BEVs are missing here."
)
left, right = st.columns(2)
show(left, charts.range_histogram(filtered_df))
show(right, charts.range_violin_plot(filtered_df))
left, right = st.columns(2)
show(left, charts.range_box_plot(filtered_df))
show(right, charts.year_range_scatter(filtered_df))

st.header("Where they are and how things relate")
left, right = st.columns(2)
show(left, charts.county_bar_chart(filtered_df))
left.caption(
    "A county is an area inside the state. Did you know? In the full dataset, King County, "
    "which includes Seattle, has 48% of the EVs but only 30% of the state's people."
)
show(right, charts.correlation_heatmap(filtered_df))