import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

MAIN_COLOR = "#0F766E"
TYPE_COLORS = {"BEV": "#0F766E", "PHEV": "#F59E0B"}

def type_pie_chart(df):
    """Pie chart: share of BEV and PHEV."""
    counts = df["ev_type"].value_counts()
    colors = [TYPE_COLORS[name] for name in counts.index]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.pie(counts, labels=counts.index, colors=colors, autopct="%1.1f%%", startangle=90)
    ax.set_title("Share of BEV and PHEV")
    return fig

def make_count_chart(df):
    """Count plot: the 10 most common makes."""
    top_makes = df["make"].value_counts().head(10).index
    top_rows = df[df["make"].isin(top_makes)]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.countplot(data=top_rows, y="make", order=top_makes, color=MAIN_COLOR, ax=ax)
    ax.set_title("Top 10 Brands")
    ax.set_xlabel("Registered vehicles")
    ax.set_ylabel("Brand")
    return fig

def yearly_line_chart(df):
    """Line chart: vehicles by model year, split by type."""
    yearly = df.groupby(["model_year", "ev_type"]).size().reset_index(name="vehicles")

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.lineplot(data=yearly, x="model_year", y="vehicles", hue="ev_type",palette=TYPE_COLORS, marker="o", ax=ax)
    ax.legend(title="Vehicle type")
    ax.set_xlabel("Model Year")
    ax.set_ylabel("Number of Vehicles")
    ax.set_title("Registered EVs by Model Year")
    return fig

def cumulative_area_chart(df):
    """Area chart: running total of vehicles by model year."""
    totals = df.groupby(["model_year", "ev_type"]).size().unstack(fill_value=0).cumsum()
    colors = [TYPE_COLORS[name] for name in totals.columns]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.stackplot(totals.index, totals.T, labels=totals.columns, colors=colors, alpha=0.8)
    ax.set_title("Cumulative Registered EVs by Model Year")
    ax.set_xlabel("Model year")
    ax.set_ylabel("Total vehicles so far")
    ax.legend(title="Vehicle type", loc="upper left")
    return fig

def no_data_chart(message):
    """Show a short message when there is nothing to draw."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.text(0.5, 0.5, message, ha="center", va="center", fontsize=13)
    ax.axis("off")
    return fig

def range_histogram(df):
    """Histogram: how electric range is spread out."""
    known = df.dropna(subset=["electric_range"])
    if known.empty:
        return no_data_chart("No recorded range for this selection")

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.histplot(data=known, x="electric_range", hue="ev_type",
                 palette=TYPE_COLORS, bins=30, ax=ax)
    ax.set_title("Electric Range (Recorded Values Only)")
    ax.set_xlabel("Electric range (miles)")
    ax.set_ylabel("Registered vehicles")
    ax.get_legend().set_title("Vehicle type")
    return fig

def range_box_plot(df):
    """Box plot: electric range for the 6 makes with the most recorded ranges."""
    known = df.dropna(subset=["electric_range"])
    if known.empty:
        return no_data_chart("No recorded range for this selection")

    top_makes = known["make"].value_counts().head(6).index
    top_rows = known[known["make"].isin(top_makes)]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.boxplot(data=top_rows, x="electric_range", y="make", hue="ev_type",
                order=top_makes, palette=TYPE_COLORS, fliersize=2, ax=ax)
    ax.set_title("Electric Range by Brand (Recorded Values Only)")
    ax.set_xlabel("Electric range (miles)")
    ax.set_ylabel("Brand")
    ax.legend(title="Vehicle type")
    return fig

def range_violin_plot(df):
    """Violin plot: the shape of electric range for each vehicle type."""
    known = df.dropna(subset=["electric_range"])
    if known.empty:
        return no_data_chart("No recorded range for this selection")

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.violinplot(data=known, x="ev_type", y="electric_range", hue="ev_type",
                   palette=TYPE_COLORS, cut=0, ax=ax)
    ax.set_title("Electric Range by Vehicle Type (Recorded Values Only)")
    ax.set_xlabel("Vehicle type")
    ax.set_ylabel("Electric range (miles)")
    return fig

def county_bar_chart(df):
    """Bar chart: the 10 counties with the largest share of vehicles."""
    share = df["county"].value_counts(normalize=True).head(10) * 100

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.barplot(x=share.values, y=share.index, color=MAIN_COLOR, ax=ax)
    ax.set_title("Top 10 Counties by Share of EVs")
    ax.set_xlabel("Share of registered vehicles (%)")
    ax.set_ylabel("County")
    return fig

def year_range_scatter(df):
    """Scatter plot: electric range against model year."""
    known = df.dropna(subset=["electric_range"])
    if known.empty:
        return no_data_chart("No recorded range for this selection")

    sample = known.sample(min(len(known), 5000), random_state=1)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.scatterplot(data=sample, x="model_year", y="electric_range", hue="ev_type",
                    palette=TYPE_COLORS, alpha=0.5, ax=ax)
    ax.set_title("Electric Range by Model Year (Sample of Recorded Values)")
    ax.set_xlabel("Model year")
    ax.set_ylabel("Electric range (miles)")
    ax.legend(title="Vehicle type")
    return fig

def correlation_heatmap(df):
    """Heatmap: how strongly the features are related."""
    numbers = df[["model_year", "electric_range", "longitude", "latitude"]].copy()
    numbers["is_bev"] = (df["ev_type"] == "BEV").astype(int)
    numbers["is_tesla"] = (df["make"] == "TESLA").astype(int)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.heatmap(numbers.corr(), annot=True, fmt=".2f", cmap="BrBG", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Correlation Between Features")
    return fig