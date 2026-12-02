"""
ISM2411 Capstone — IT Help Desk Ticket Analysis
Author: Declan Heuman
Date: December 2026

Business Questions:
  1. Which IT support categories generate the most revenue, and which receive the most tickets?
  2. How does ticket priority affect resolution time and customer satisfaction?
  3. Which communication channel provides the fastest resolutions and highest customer satisfaction?

AI Disclosure: AI assistance was used to help organize and draft code and report text.
All numerical results are calculated directly from the supplied dataset.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# ── PATHS ─────────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "capstone_it_helpdesk.csv"
CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

# ── 1. LOAD ───────────────────────────────────────────────────
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
print("\nRaw data information:")
df.info()
print("\nMissing values:")
print(df.isnull().sum())
print("\nDescriptive statistics:")
print(df.describe(include="all"))

# ── 2. CLEAN ──────────────────────────────────────────────────
# Standardize column names so they are consistent and easy to reference.
df.columns = df.columns.str.lower().str.replace(" ", "_", regex=False)

# Parse dates with mixed formats. Invalid dates and placeholders become NaT.
# We retain tickets with unknown dates because date is not required for the
# three selected analyses; dropping them would discard otherwise useful records.
df["opened_date"] = pd.to_datetime(
    df["opened_date"], errors="coerce", format="mixed"
)

# Convert currency text to numeric values. Remove dollar signs and commas,
# and move the minus sign in strings such as "-$140.47" into numeric form.
# Negative billed amounts are retained because they represent adjustments/credits.
df["billed_amount"] = (
    df["billed_amount"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.replace("-$", "-", regex=False)
)
df["billed_amount"] = pd.to_numeric(df["billed_amount"], errors="coerce")

# Normalize category text and correct misspellings found during inspection.
df["category"] = df["category"].str.strip().str.title()
df["category"] = df["category"].replace({
    "Netwrok": "Network",
    "Hard Ware": "Hardware"
})

# Normalize other text fields to remove inconsistent spaces and capitalization.
for column in ["priority", "channel", "client_size"]:
    df[column] = df[column].str.strip().str.title()

# Keep missing channel values visible as "Unknown" rather than guessing a channel.
df["channel"] = df["channel"].fillna("Unknown")

# Satisfaction is a survey response. Leave missing ratings blank rather than
# inventing customer opinions; pandas excludes missing values from averages.
# Remove exact duplicate rows so repeated tickets do not inflate results.
before_duplicates = len(df)
df = df.drop_duplicates()
duplicates_removed = before_duplicates - len(df)

# The value 9,999 hours is an impossible placeholder identified by describe().
# Remove those records from resolution-time analysis and the cleaned dataset.
impossible_count = int((df["resolution_hours"] == 9999).sum())
df = df[df["resolution_hours"] != 9999].copy()

# Remove rows with an unparseable billed amount because revenue analysis requires it.
# The supplied file contains valid currency strings, so this is a defensive check.
df = df.dropna(subset=["billed_amount"])

print("\nDuplicates removed:", duplicates_removed)
print("Impossible resolution records removed:", impossible_count)
print("Clean shape:", df.shape)
print("\nClean category counts:")
print(df["category"].value_counts())

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
# Create a month field for possible future time-series analysis.
df["month"] = df["opened_date"].dt.month

# ── 4. DESCRIPTIVE SUMMARY ────────────────────────────────────
print("\nDescriptive statistics (clean):")
print(df[["resolution_hours", "billed_amount", "satisfaction"]].describe())
print("\nTotal net billed amount: ${:,.2f}".format(df["billed_amount"].sum()))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Which IT support categories generate the most revenue, and which receive the most tickets?
category_summary = (
    df.groupby("category")
    .agg(
        tickets=("ticket_id", "count"),
        total_billed=("billed_amount", "sum"),
        average_billed=("billed_amount", "mean")
    )
    .sort_values("total_billed", ascending=False)
)
print("\nBusiness Question 1 — Category performance:")
print(category_summary)

fig, ax1 = plt.subplots(figsize=(10, 6))
category_order = category_summary.index
x = list(range(len(category_order)))
bars = ax1.bar(x, category_summary["total_billed"], color="steelblue", alpha=0.8)
ax1.set_title("Billed Revenue and Ticket Volume by Support Category")
ax1.set_xlabel("Support Category")
ax1.set_ylabel("Total Billed Amount ($)")
ax1.set_xticks(x, category_order, rotation=35, ha="right")
ax1.grid(axis="y", alpha=0.25)
ax2 = ax1.twinx()
ax2.plot(x, category_summary["tickets"], color="darkorange", marker="o", linewidth=2)
ax2.set_ylabel("Number of Tickets")
for bar, value in zip(bars, category_summary["total_billed"]):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             f"${value/1000:,.0f}K", ha="center", va="bottom", fontsize=8)
plt.tight_layout()
plt.savefig(CHART_DIR / "question1_category_revenue.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# Finding: Hardware produced the highest total billed amount, while Password Reset
# had the highest ticket volume. This indicates that high-revenue work and high-volume
# work are not necessarily the same service category.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# How does ticket priority affect resolution time and customer satisfaction?
priority_order = ["Low", "Medium", "High", "Critical"]
priority_summary = (
    df.groupby("priority")
    .agg(
        tickets=("ticket_id", "count"),
        average_resolution=("resolution_hours", "mean"),
        average_satisfaction=("satisfaction", "mean")
    )
    .reindex(priority_order)
)
print("\nBusiness Question 2 — Priority performance:")
print(priority_summary)

fig, ax1 = plt.subplots(figsize=(9, 6))
x = list(range(len(priority_summary)))
bars = ax1.bar(x, priority_summary["average_resolution"], width=0.55, color="steelblue")
ax1.set_xticks(x, priority_summary.index)
ax1.set_title("Resolution Time and Satisfaction by Ticket Priority")
ax1.set_xlabel("Ticket Priority")
ax1.set_ylabel("Average Resolution Time (hours)")
ax1.grid(axis="y", alpha=0.25)
for bar, value in zip(bars, priority_summary["average_resolution"]):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             f"{value:.1f} hrs", ha="center", va="bottom")
ax2 = ax1.twinx()
ax2.plot(x, priority_summary["average_satisfaction"], color="darkorange",
         marker="o", linewidth=2, label="Average satisfaction")
ax2.set_ylabel("Average Satisfaction (1–5)")
ax2.set_ylim(0, 5)
plt.tight_layout()
plt.savefig(CHART_DIR / "question2_priority_resolution.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# Finding: Critical tickets averaged more resolution hours than Low-priority tickets,
# while their average satisfaction was lower. This suggests that response and escalation
# processes for urgent tickets deserve management attention.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Which communication channel provides the fastest resolutions and highest satisfaction?
channel_summary = (
    df[df["channel"] != "Unknown"]
    .groupby("channel")
    .agg(
        tickets=("ticket_id", "count"),
        average_resolution=("resolution_hours", "mean"),
        average_satisfaction=("satisfaction", "mean")
    )
    .sort_values("average_resolution")
)
print("\nBusiness Question 3 — Channel performance:")
print(channel_summary)

fig, ax1 = plt.subplots(figsize=(9, 6))
channel_order = channel_summary.index
x = list(range(len(channel_order)))
bars = ax1.bar(x, channel_summary["average_resolution"], color="steelblue")
ax1.set_xticks(x, channel_order)
ax1.set_title("Resolution Time and Satisfaction by Support Channel")
ax1.set_xlabel("Support Channel")
ax1.set_ylabel("Average Resolution Time (hours)")
ax1.grid(axis="y", alpha=0.25)
for bar, value in zip(bars, channel_summary["average_resolution"]):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             f"{value:.1f} hrs", ha="center", va="bottom")
ax2 = ax1.twinx()
ax2.plot(x, channel_summary["average_satisfaction"], color="darkorange",
         marker="o", linewidth=2)
ax2.set_ylabel("Average Satisfaction (1–5)")
ax2.set_ylim(0, 5)
plt.tight_layout()
plt.savefig(CHART_DIR / "question3_channel_resolution.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

# Finding: Chat had the lowest average resolution time and the highest average
# satisfaction among the named support channels, making it a strong candidate
# for further investment and customer adoption.

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv(BASE_DIR / "data" / "clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")
