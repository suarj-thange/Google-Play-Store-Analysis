# ============================================================
# GOOGLE PLAY STORE - INTERNSHIP DASHBOARD
# Tasks 1, 2, 3, 4, 5, 6 | Elevance Skills
# ============================================================

from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from scipy.cluster.hierarchy import linkage, leaves_list


import streamlit.components.v1 as components

# ------------------------------------------------------------
# 1. PAGE CONFIGURATION AND PATHS
# ------------------------------------------------------------

st.set_page_config(
    page_title="Google Play Store Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(r"C:\Google Play Store Internship")
DATASET_DIR = BASE_DIR / "Dataset"

PLAY_STORE_FILE = DATASET_DIR / "Play Store Data.csv"
USER_REVIEWS_FILE = DATASET_DIR / "User Reviews.csv"
TASK2_FILE = BASE_DIR / "Task2_Final_Filtered_Data.csv"

# If Task 2 file was saved in Dataset instead, check there too.
if not TASK2_FILE.exists():
    alternate_task2 = DATASET_DIR / "Task2_Final_Filtered_Data.csv"
    if alternate_task2.exists():
        TASK2_FILE = alternate_task2

IST = ZoneInfo("Asia/Kolkata")


def current_ist():
    return datetime.now(IST)


def task_available(start_hour, end_hour):
    now = current_ist()
    return start_hour <= now.hour < end_hour


def show_time_message(start_text, end_text):
    now = current_ist()
    st.info(
        f"This visualization is available only between {start_text} "
        f"and {end_text} IST. Current IST: {now.strftime('%I:%M %p')}"
    )


# ------------------------------------------------------------
# 2. COMMON DATA LOADING
# ------------------------------------------------------------

@st.cache_data(show_spinner="Loading Play Store datasets...")
def load_original_data():
    play_store = pd.read_csv(PLAY_STORE_FILE)
    user_reviews = pd.read_csv(USER_REVIEWS_FILE)
    return play_store, user_reviews


@st.cache_data(show_spinner="Preparing Task 1 analysis...")
def prepare_task1_data():
    play_store, user_reviews = load_original_data()

    play_store_clean = play_store.drop_duplicates().copy()
    user_reviews_clean = user_reviews.drop_duplicates().copy()

    play_store_clean["Reviews"] = pd.to_numeric(
        play_store_clean["Reviews"], errors="coerce"
    )

    def convert_size(size):
        if pd.isna(size) or str(size).strip() == "Varies with device":
            return np.nan
        size = str(size).strip()
        try:
            if size.endswith("M"):
                return float(size[:-1])
            if size.endswith("k"):
                return float(size[:-1]) / 1024
        except ValueError:
            return np.nan
        return np.nan

    play_store_clean["Size"] = play_store_clean["Size"].apply(convert_size)
    play_store_clean["Installs"] = (
        play_store_clean["Installs"].astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("+", "", regex=False)
    )
    play_store_clean["Installs"] = pd.to_numeric(
        play_store_clean["Installs"], errors="coerce"
    )
    play_store_clean["Price"] = (
        play_store_clean["Price"].astype(str)
        .str.replace("$", "", regex=False)
    )
    play_store_clean["Price"] = pd.to_numeric(
        play_store_clean["Price"], errors="coerce"
    )
    play_store_clean["Type"] = play_store_clean["Type"].replace("0", np.nan)
    play_store_clean["Rating"] = pd.to_numeric(
        play_store_clean["Rating"], errors="coerce"
    )
    play_store_clean["Last Updated"] = pd.to_datetime(
        play_store_clean["Last Updated"], errors="coerce"
    )

    # Clean review fields and create per-app sentiment summary.
    user_reviews_clean["Sentiment_Polarity"] = pd.to_numeric(
        user_reviews_clean["Sentiment_Polarity"], errors="coerce"
    )
    user_reviews_clean["Sentiment_Subjectivity"] = pd.to_numeric(
        user_reviews_clean["Sentiment_Subjectivity"], errors="coerce"
    )
    user_reviews_clean = user_reviews_clean.dropna(
        subset=["App", "Sentiment", "Sentiment_Polarity", "Sentiment_Subjectivity"]
    )

    sentiment_summary = user_reviews_clean.groupby("App").agg(
        Average_Polarity=("Sentiment_Polarity", "mean"),
        Average_Subjectivity=("Sentiment_Subjectivity", "mean"),
        Total_Reviews=("Sentiment", "count")
    ).reset_index()

    sentiment_counts = pd.crosstab(
        user_reviews_clean["App"], user_reviews_clean["Sentiment"]
    ).reset_index()
    sentiment_summary = sentiment_summary.merge(
        sentiment_counts, on="App", how="left"
    )

    merged = play_store_clean.merge(sentiment_summary, on="App", how="left")

    task1 = merged.copy()
    task1 = task1[
        (task1["Rating"] >= 4.0) &
        (task1["Size"] > 10) &
        (task1["Installs"] >= 10000) &
        (task1["Reviews"] > 1000) &
        (task1["Last Updated"].dt.month == 1) &
        (~task1["App"].astype(str).str.contains(r"\d", regex=True, na=False))
    ].copy()

    category_metrics = task1.groupby("Category").apply(
        lambda x: pd.Series({
            "Weighted Rating": np.average(x["Rating"], weights=x["Reviews"]),
            "Total Reviews": x["Reviews"].sum(),
            "Total Installs": x["Installs"].sum(),
            "Average Size": x["Size"].mean(),
            "Engagement Rate": (x["Reviews"].sum() / x["Installs"].sum()) * 100,
            "January Updated Apps": x["App"].nunique()
        }), include_groups=False
    ).reset_index()

    return category_metrics


@st.cache_data(show_spinner="Preparing Task 3 analysis...")
def prepare_task3_data():
    play_store, _ = load_original_data()
    data = play_store.copy()

    data["Installs"] = (
        data["Installs"].astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("+", "", regex=False)
    )
    data["Installs"] = pd.to_numeric(data["Installs"], errors="coerce")
    data["Reviews"] = pd.to_numeric(data["Reviews"], errors="coerce")
    data["Price"] = pd.to_numeric(
        data["Price"].astype(str).str.replace("$", "", regex=False),
        errors="coerce"
    )
    data["Rating"] = pd.to_numeric(data["Rating"], errors="coerce")
    data["Android Ver"] = pd.to_numeric(
        data["Android Ver"].astype(str).str.extract(r"(\d+\.?\d*)")[0],
        errors="coerce"
    )

    def convert_size(size):
        size = str(size).strip()
        try:
            if size.endswith("M"):
                return float(size[:-1])
            if size.endswith("k"):
                return float(size[:-1]) / 1024
        except ValueError:
            return np.nan
        return np.nan

    data["Size"] = data["Size"].apply(convert_size)
    data["Revenue"] = np.where(
        data["Type"] == "Paid", data["Installs"] * data["Price"], 0
    )

    filtered = data[
        (data["Installs"] >= 10000) &
        (data["Android Ver"] > 4.0) &
        (data["Size"] > 15) &
        (data["Content Rating"] == "Everyone") &
        (data["App"].astype(str).str.len() <= 30) &
        (
            (data["Type"] == "Free") |
            ((data["Type"] == "Paid") & (data["Revenue"] > 10000))
        )
    ].copy()

    top5 = (
        filtered.groupby("Category")["Installs"]
        .sum().sort_values(ascending=False).head(5).index.tolist()
    )
    selected = filtered[filtered["Category"].isin(top5)].copy()

    def weighted_rating(group):
        valid = group.dropna(subset=["Rating", "Reviews"])
        valid = valid[valid["Reviews"] > 0]
        if valid.empty:
            return np.nan
        return np.average(valid["Rating"], weights=valid["Reviews"])

    performance = selected.groupby(["Category", "Type"]).apply(
        lambda x: pd.Series({
            "Average Installs": x["Installs"].mean(),
            "Weighted Rating": weighted_rating(x),
            "Total Reviews": x["Reviews"].sum(),
            "Average Size": x["Size"].mean(),
            "Revenue": x["Revenue"].sum(),
            "Engagement Rate": (x["Reviews"].sum() / x["Installs"].sum()) * 100
        }), include_groups=False
    ).reset_index()

    overall = selected.groupby("Type").apply(
        lambda x: pd.Series({
            "Average Installs": x["Installs"].mean(),
            "Weighted Rating": weighted_rating(x),
            "Total Reviews": x["Reviews"].sum(),
            "Average Size": x["Size"].mean(),
            "Revenue": x["Revenue"].sum(),
            "Engagement Rate": (x["Reviews"].sum() / x["Installs"].sum()) * 100
        }), include_groups=False
    ).reset_index()
    overall.insert(0, "Category", "Overall")

    comparison = pd.concat([performance, overall], ignore_index=True)
    metrics = [
        "Average Installs", "Weighted Rating", "Total Reviews",
        "Average Size", "Revenue", "Engagement Rate"
    ]
    for metric in metrics:
        comparison[metric + "_Normalized"] = (
            comparison[metric].rank(pct=True) * 100
        )
    normalized_cols = [metric + "_Normalized" for metric in metrics]
    comparison["Composite Score"] = comparison[normalized_cols].mean(axis=1).round(2)
    return comparison, metrics


@st.cache_data(show_spinner="Loading Task 2 country-level data...")
def load_task2_data():
    if not TASK2_FILE.exists():
        raise FileNotFoundError(
            f"Task 2 prepared CSV was not found: {TASK2_FILE}. "
            "Run the export cell in your Task 2 notebook first."
        )
    return pd.read_csv(TASK2_FILE)


# ------------------------------------------------------------
# 3. DASHBOARD HEADER
# ------------------------------------------------------------

st.title("📊 Google Play Store Analytics Dashboard")
st.markdown("Internship Project | Elevance Skills")
st.markdown(
    "Explore app performance through clustered heatmaps, "
    "hierarchical sunbursts, radar charts, calendar heatmaps, "
    "interactive hexbin density analysis and Interactive Steamgraph"
)

st.markdown(
    "Google Play Store Analytics Internship Dashboard | "
    "All availability windows use Asia/Kolkata (IST). "
    "If the dashboard remains open across a time boundary, refresh the page "
    "to update which visualization is visible."
)

# ------------------------------------------------------------
# 4. TASK 1 - CLUSTERED HEATMAP (3 PM TO 5 PM IST)
# ------------------------------------------------------------



# ------------------------------------------------------------
# 4. TASK 1 - CLUSTERED HEATMAP (3 PM TO 5 PM IST)
# ------------------------------------------------------------

st.header("Task 1 – Clustered Heatmap")
st.caption("Available daily from 3:00 PM to 5:00 PM IST")

if task_available(15, 17):

    try:
        # Load prepared category-level metrics
        category_metrics = prepare_task1_data()

        if category_metrics.empty:
            st.warning("No categories met the Task 1 eligibility filters.")

        else:
            metrics1 = [
                "Weighted Rating",
                "Total Reviews",
                "Total Installs",
                "Average Size",
                "Engagement Rate",
                "January Updated Apps"
            ]

            # ------------------------------------------------
            # METRIC WEIGHT SLIDERS
            # ------------------------------------------------

            st.write("Adjust the importance of each performance metric:")

            weight_cols = st.columns(3)
            weights = {}

            defaults = [1, 1, 1, 1, 1, 1]

            for i, metric in enumerate(metrics1):

                with weight_cols[i % 3]:

                    weights[metric] = st.slider(
                        metric,
                        min_value=0.0,
                        max_value=5.0,
                        value=float(defaults[i]),
                        step=0.25,
                        key=f"task1_weight_{i}"
                    )

            # ------------------------------------------------
            # HEATMAP VIEW SELECTION
            # ------------------------------------------------

            view = st.radio(
                "Heatmap view",
                ["Z-score Normalized", "Raw Values"],
                horizontal=True,
                key="task1_view"
            )

            # ------------------------------------------------
            # Z-SCORE NORMALIZATION
            # ------------------------------------------------

            weighted_metrics = category_metrics.copy()

            for metric in metrics1:

                mean = category_metrics[metric].mean()
                std = category_metrics[metric].std()

                if pd.notna(std) and std != 0:

                    weighted_metrics[metric] = (
                        category_metrics[metric] - mean
                    ) / std

                else:
                    weighted_metrics[metric] = 0

            # Replace any remaining invalid values
            weighted_metrics[metrics1] = (
                weighted_metrics[metrics1]
                .replace([np.inf, -np.inf], np.nan)
                .fillna(0)
            )

            # ------------------------------------------------
            # CALCULATE WEIGHTED COMPOSITE SCORE
            # ------------------------------------------------

            total_weight = sum(weights.values())

            if total_weight == 0:

                st.warning(
                    "Increase at least one metric weight "
                    "to calculate the category ranking."
                )

            else:

                weighted_metrics["Composite Score"] = sum(
                    weighted_metrics[metric] * weights[metric]
                    for metric in metrics1
                ) / total_weight

                # Rank categories by composite score
                ranked = weighted_metrics.sort_values(
                    "Composite Score",
                    ascending=False
                ).reset_index(drop=True)

                # Select top 10 categories
                top10 = ranked.head(10).copy()

                # ------------------------------------------------
                # HIERARCHICAL CLUSTERING
                # ------------------------------------------------

                if len(top10) >= 2:

                    cluster_order = leaves_list(
                        linkage(
                            top10[metrics1].values,
                            method="ward"
                        )
                    )

                    clustered = top10.iloc[cluster_order].copy()

                else:
                    clustered = top10.copy()

                # ------------------------------------------------
                # SELECT HEATMAP VALUES
                # ------------------------------------------------

                if view == "Z-score Normalized":

                    heatmap_values = (
                        clustered.set_index("Category")[metrics1]
                    )

                else:

                    raw_metrics = (
                        category_metrics
                        .set_index("Category")[metrics1]
                    )

                    heatmap_values = raw_metrics.loc[
                        clustered["Category"]
                    ]

                # ------------------------------------------------
                # IDENTIFY TOP 3 AND BOTTOM 3 CATEGORIES
                # ------------------------------------------------

                highest_3 = (
                    top10.nlargest(3, "Composite Score")["Category"]
                    .tolist()
                )

                lowest_3 = (
                    top10.nsmallest(3, "Composite Score")["Category"]
                    .tolist()
                )

                category_labels = []

                for category in clustered["Category"]:

                    if category in highest_3:
                        category_labels.append("TOP 3 - " + category)

                    elif category in lowest_3:
                        category_labels.append("BOTTOM 3 - " + category)

                    else:
                        category_labels.append(category)

                # ------------------------------------------------
                # CREATE CLUSTERED HEATMAP
                # ------------------------------------------------

                heatmap = go.Figure(
                    data=go.Heatmap(

                        z=heatmap_values.values,

                        x=metrics1,

                        y=category_labels,

                        colorscale="RdYlGn",

                        zmid=(
                            0 if view == "Z-score Normalized"
                            else None
                        ),

                        # Display numerical values inside cells
                        text=heatmap_values.values,

                        texttemplate="%{text:.2f}",

                        textfont=dict(
                            size=12,
                            color="black"
                        ),

                        colorbar=dict(
                            title=(
                                "Z-score"
                                if view == "Z-score Normalized"
                                else "Metric Value"
                            ),
                            thickness=15,
                            len=0.85
                        ),

                        hovertemplate=(
                            "Category: %{y}<br>"
                            "Metric: %{x}<br>"
                            "Value: %{z:.3f}"
                            "<extra></extra>"
                        )
                    )
                )

                # ------------------------------------------------
                # HEATMAP LAYOUT
                # ------------------------------------------------

                heatmap.update_layout(

                    title=dict(
                        text=(
                            f"Top 10 App Categories - "
                            f"Clustered Heatmap ({view})"
                        ),
                        x=0.01,
                        xanchor="left"
                    ),

                    xaxis_title="Performance Metrics",

                    yaxis_title="App Categories",

                    yaxis=dict(
                        autorange="reversed",
                        automargin=True
                    ),

                    xaxis=dict(
                        automargin=True,
                        tickangle=0
                    ),

                    height=600,

                    margin=dict(
                        l=180,
                        r=70,
                        t=70,
                        b=100
                    ),

                    template="plotly_white",

                    paper_bgcolor="white",

                    plot_bgcolor="white",

                    font=dict(
                        family="Arial",
                        size=11,
                        color="black"
                    )
                )

                # ------------------------------------------------
                # DISPLAY HEATMAP
                # ------------------------------------------------

                st.plotly_chart(
                    heatmap,
                    use_container_width=True,
                    config={
                        "displayModeBar": True,
                        "responsive": True
                    }
                )

                # ------------------------------------------------
                # CATEGORY COMPOSITE RANKING TABLE
                # ------------------------------------------------

                st.subheader("Category Composite Ranking")

                ranking_table = ranked[
                    ["Category", "Composite Score"]
                ].copy()

                ranking_table.insert(
                    0,
                    "Rank",
                    range(1, len(ranking_table) + 1)
                )

                st.dataframe(
                    ranking_table.round(3),
                    use_container_width=True,
                    hide_index=True
                )

    except Exception as e:

        st.error(f"Task 1 could not be loaded: {e}")

else:

    show_time_message("3:00 PM", "5:00 PM")


st.divider()



# ------------------------------------------------------------
# 5. TASK 2 - HIERARCHICAL SUNBURST (6 PM TO 8 PM IST)
# ------------------------------------------------------------

st.header("Task 2 – Hierarchical Sunburst Chart")
st.caption("Available daily from 6:00 PM to 8:00 PM IST")

if task_available(18, 20):
    st.success("Task 2 Visualization is currently available!")
    try:
        task2 = load_task2_data()
        required = [
            "Country", "Category", "App Type", "Rating Band",
            "Rating", "Estimated Installs", "Review Count"
        ]
        missing = [c for c in required if c not in task2.columns]
        if missing:
            st.error(f"Task 2 CSV is missing required columns: {missing}")
        else:
            task2["Estimated Installs"] = pd.to_numeric(
                task2["Estimated Installs"], errors="coerce"
            )
            task2["Review Count"] = pd.to_numeric(
                task2["Review Count"], errors="coerce"
            )
            task2["Rating"] = pd.to_numeric(task2["Rating"], errors="coerce")
            task2 = task2.dropna(subset=required).copy()

            # Apply the requested display translation when the category exists.
            task2["Category"] = task2["Category"].replace({
                "PRODUCTIVITY": "Productividad",
                "BUSINESS": "வணிகம்",
                "TRAVEL_AND_LOCAL": "Voyages et infos locales"
            })

            hierarchy = ["Country", "Category", "App Type", "Rating Band"]
            nodes = []
            root_id = "ALL_COUNTRY_APPS"

            def add_node(node_id, label, parent, group):
                installs = group["Estimated Installs"].sum()
                reviews = group["Review Count"].sum()
                rating = (
                    np.average(group["Rating"], weights=group["Review Count"])
                    if reviews > 0 else np.nan
                )
                nodes.append({
                    "id": node_id,
                    "label": str(label),
                    "parent": parent,
                    "installs": installs,
                    "reviews": reviews,
                    "rating": rating
                })

            total_reviews = task2["Review Count"].sum()
            root_rating = (
                np.average(task2["Rating"], weights=task2["Review Count"])
                if total_reviews > 0 else np.nan
            )
            nodes.append({
                "id": root_id,
                "label": "All Apps",
                "parent": "",
                "installs": task2["Estimated Installs"].sum(),
                "reviews": total_reviews,
                "rating": root_rating
            })

            for depth in range(1, len(hierarchy) + 1):
                levels = hierarchy[:depth]
                for keys, group in task2.groupby(levels, observed=True, dropna=True):
                    if not isinstance(keys, tuple):
                        keys = (keys,)
                    node_id = "|".join(map(str, keys))
                    parent_id = root_id if depth == 1 else "|".join(map(str, keys[:-1]))
                    add_node(node_id, keys[-1], parent_id, group)

            nodes_df = pd.DataFrame(nodes)
            parent_totals = nodes_df.set_index("id")["installs"].to_dict()
            nodes_df["parent_installs"] = nodes_df["parent"].map(parent_totals)
            nodes_df["contribution"] = np.where(
                nodes_df["parent_installs"] > 0,
                nodes_df["installs"] / nodes_df["parent_installs"] * 100,
                100
            )
            custom = np.column_stack([
                nodes_df["rating"].fillna(0),
                nodes_df["reviews"],
                nodes_df["contribution"],
                nodes_df["installs"] > 1_000_000
            ])
            border_colors = [
                "#FFD700" if value > 1_000_000 else "white"
                for value in nodes_df["installs"]
            ]

            sunburst = go.Figure(go.Sunburst(
                ids=nodes_df["id"],
                labels=nodes_df["label"],
                parents=nodes_df["parent"],
                values=nodes_df["installs"],
                branchvalues="total",
                maxdepth=4,
                marker=dict(
                    colors=nodes_df["rating"],
                    colorscale="RdYlGn",
                    cmin=4,
                    cmax=5,
                    colorbar=dict(title="Weighted Average Rating"),
                    line=dict(color=border_colors, width=2)
                ),
                customdata=custom,
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Estimated Minimum Installs: %{value:,.0f}<br>"
                    "Weighted Average Rating: %{customdata[0]:.2f}<br>"
                    "Review Count: %{customdata[1]:,.0f}<br>"
                    "Contribution to Parent: %{customdata[2]:.2f}%<br>"
                    "Above 1 Million Installs: %{customdata[3]}"
                    "<extra></extra>"
                )
            ))
            sunburst.update_layout(
                title="Country → Category → App Type → Rating Band",
                height=800,
                template="plotly_white",
                margin=dict(t=70, l=10, r=10, b=10)
            )
            st.plotly_chart(sunburst, use_container_width=True)
            st.caption(
                "Install values are estimated minimum country-level installs. "
                "App-size eligibility uses matched historical size data."
            )
            st.write(
                f"Eligible country-app records: **{len(task2):,}** | "
                f"Countries: **{task2['Country'].nunique()}** | "
                f"Categories: **{task2['Category'].nunique()}**"
            )
    except Exception as e:
        st.error(f"Task 2 could not be loaded: {e}")
else:
    show_time_message("6:00 PM", "8:00 PM")

st.divider()

# ------------------------------------------------------------
# 6. TASK 3 - INTERACTIVE RADAR CHART (1 PM TO 2 PM IST)
# ------------------------------------------------------------

st.header("Task 3 – Interactive Radar Chart")
st.caption("Available daily from 1:00 PM to 2:00 PM IST")

if task_available(13, 14):
    st.success("Task 3 Visualization is currently available!")
    try:
        comparison, radar_metrics_list = prepare_task3_data()
        category_options = ["Overall"] + sorted(
            comparison.loc[
                comparison["Category"] != "Overall", "Category"
            ].dropna().unique().tolist()
        )
        selected_category = st.selectbox(
            "Select app category", category_options,
            key="task3_category"
        )
        selected = comparison[
            comparison["Category"] == selected_category
        ]

        radar_labels = [
            "Average Installs", "Weighted Rating", "Total Reviews",
            "Average Size", "Revenue", "Engagement Rate"
        ]
        normalized_columns = [m + "_Normalized" for m in radar_metrics_list]
        radar = go.Figure()

        for app_type in ["Free", "Paid"]:
            row = selected[selected["Type"] == app_type]
            if not row.empty:
                values = row[normalized_columns].iloc[0].fillna(0).tolist()
                radar.add_trace(go.Scatterpolar(
                    r=values + [values[0]],
                    theta=radar_labels + [radar_labels[0]],
                    fill="toself",
                    name=app_type
                ))

        if len(selected) == 2:
            scores = selected.set_index("Type")["Composite Score"]
            better_type = scores.idxmax()
            radar_title = (
                f"{selected_category}: {better_type} Apps Perform Better "
                f"({scores[better_type]:.2f})"
            )
        else:
            radar_title = f"{selected_category} App Performance Comparison"

        radar.update_layout(
            title=radar_title,
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=True,
            template="plotly_white",
            height=650
        )
        st.plotly_chart(radar, use_container_width=True)
        st.subheader("Composite Performance Scores")
        st.dataframe(
            selected[["Category", "Type", "Composite Score"]],
            use_container_width=True
        )
    except Exception as e:
        st.error(f"Task 3 could not be loaded: {e}")
else:
    show_time_message("1:00 PM", "2:00 PM")

# ------------------------------------------------------------
# 7. FOOTER
# ------------------------------------------------------------


# ==========================================
# TASK 4: CALENDAR HEATMAP
# Available from 6 PM to 9 PM IST
# ==========================================

st.header("Task 4: Calendar Heatmap")
st.caption("Available daily from 6:00 PM to 9:00 PM IST")

india_time = datetime.now(ZoneInfo("Asia/Kolkata"))

if 18 <= india_time.hour < 21:

    st.success("Task 4 Visualization is currently available!")

    html_path = (
        Path(__file__).parent /
        "task4_calendar_heatmap.html"
    )

    if html_path.exists():
        html_content = html_path.read_text(encoding="utf-8")

        components.html(
            html_content,
            height=650,
            scrolling=True
        )
    else:
        st.error("Task 4 HTML visualization file not found.")

else:
    show_time_message("6:00 PM", "9:00 PM")


# ==========================================
# TASK 5: INTERACTIVE HEXBIN DENSITY CHART
# Available from 5 PM to 7 PM IST
# ==========================================

st.divider()
st.header("Task 5: Interactive Hexbin Density Chart")
st.caption(
    "App Size vs Rating | Colour intensity represents "
    "average installs | Daily Available from 5:00 PM to 7:00 PM IST"
)

if task_available(17, 19):

    st.success("Task 5 Visualization is currently available!")

    html_path = (
        BASE_DIR /
        "Dashboard" /
        "Task_5_Hexbin_Density_Chart.html"
    )

    if html_path.exists():

        html_content = html_path.read_text(encoding="utf-8")

        components.html(
            html_content,
            height=850,
            scrolling=True
        )

    else:
        st.error(
            f"Task 5 HTML visualization file not found: {html_path}"
        )

else:
    show_time_message("5:00 PM", "7:00 PM")


# ==========================================
# TASK 6: INTERACTIVE STREAMGRAPH
# Available from 4 PM to 6 PM IST
# ==========================================

st.divider()

st.header("Task 6: Interactive Streamgraph")

st.caption(
    "Monthly App Update Activity | Category-wise Trends | "
    "Cumulative Activity | Growth Analysis | Daily Available From 4:00 PM to 6:00 PM IST "
)

if task_available(16, 18):

    st.success("Task 6 Visualization is currently available!")

    st.info(
        "Data note: This visualization uses monthly app-update "
        "activity based on Last Updated dates as a proxy. "
        "The source dataset does not contain historical monthly installs."
    )

    html_path = (
        BASE_DIR / "Dashboard" /
        "Task_6_Interactive_Streamgraph.html"
    )

    if html_path.exists():

        html_content = html_path.read_text(encoding="utf-8")

        components.html(
            html_content,
            height=850,
            scrolling=True
        )

    else:
        st.error(
            f"Task 6 HTML visualization file not found: {html_path}"
        )

else:
    show_time_message("4:00 PM", "6:00 PM")