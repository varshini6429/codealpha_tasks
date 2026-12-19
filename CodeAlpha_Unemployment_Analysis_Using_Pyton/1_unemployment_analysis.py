"""Unemployment Analysis with Python

Keep this file in the same folder as the two original CSV files:
  2_Unemployment in India..csv
  3_Unemployment_Rate_upto_11_2020.csv
All charts open together after the analysis finishes.
"""


# ---------- 1. Import Libraries ----------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 5)


# ---------- 2. Load the Data ----------
BASE_DIR = Path(__file__).resolve().parent
df1_path = BASE_DIR / "2_Unemployment in India..csv"
df2_path = BASE_DIR / "3_Unemployment_Rate_upto_11_2020.csv"

df1 = pd.read_csv(df1_path, encoding="utf-8-sig")
df2 = pd.read_csv(df2_path, encoding="utf-8-sig")

print("File 1 shape:", df1.shape)
print("File 2 shape:", df2.shape)
print(df1.head())

print(df2.head())

df1.info()
print()
df2.info()


# ---------- 3. Clean the Data ----------
# --- File 1 ---
df1.columns = df1.columns.str.strip()
print("Empty rows in file 1:", df1.isna().all(axis=1).sum())
df1 = df1.dropna(how="all")
for col in ["Region", "Frequency", "Area"]:
    df1[col] = df1[col].str.strip()
df1["Date"] = pd.to_datetime(df1["Date"].str.strip(), format="%d-%m-%Y")
df1 = df1.rename(columns={
    "Estimated Unemployment Rate (%)": "Unemployment_Rate",
    "Estimated Employed": "Employed",
    "Estimated Labour Participation Rate (%)": "Labour_Participation",
})
df1 = df1.drop_duplicates().reset_index(drop=True)

# --- File 2 ---
df2.columns = df2.columns.str.strip()
df2.columns = ["Region", "Date", "Frequency", "Unemployment_Rate", "Employed",
               "Labour_Participation", "Zone", "Longitude", "Latitude"]
for col in ["Region", "Frequency", "Zone"]:
    df2[col] = df2[col].str.strip()
df2["Date"] = pd.to_datetime(df2["Date"].str.strip(), format="%d-%m-%Y")
df2 = df2.drop_duplicates().reset_index(drop=True)

print("File 1 after cleaning:", df1.shape, "| missing values:", df1.isna().sum().sum())
print("File 2 after cleaning:", df2.shape, "| missing values:", df2.isna().sum().sum())
print("File 1 period:", df1["Date"].min().date(), "to", df1["Date"].max().date())
print("File 2 period:", df2["Date"].min().date(), "to", df2["Date"].max().date())

df1.to_csv(BASE_DIR / "4_cleaned_unemployment_india.csv", index=False)
df2.to_csv(BASE_DIR / "5_cleaned_unemployment_2020.csv", index=False)
print("Saved cleaned files")


# ---------- 4.1 Summary statistics ----------
print(df1[["Unemployment_Rate", "Employed", "Labour_Participation"]].describe().round(2))


# ---------- 4.2 Distribution of the unemployment rate ----------
plt.figure(figsize=(8, 4))
sns.histplot(df1["Unemployment_Rate"], bins=30, kde=True, color="steelblue")
plt.title("Distribution of Unemployment Rate (all states, May 2019 - Jun 2020)")
plt.xlabel("Unemployment Rate (%)")


# ---------- 4.3 Average unemployment rate by state ----------
state_avg = df1.groupby("Region")["Unemployment_Rate"].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 8))
sns.barplot(x=state_avg.values, y=state_avg.index, color="steelblue")
plt.title("Average Unemployment Rate by State (May 2019 - Jun 2020)")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("")


# ---------- 4.4 Rural vs Urban ----------
area_avg = df1.groupby("Area")["Unemployment_Rate"].mean().round(2)
print(area_avg)

plt.figure(figsize=(5, 4))
sns.barplot(x=area_avg.index, y=area_avg.values, palette=["seagreen", "indianred"], hue=area_avg.index, legend=False)
plt.title("Average Unemployment Rate: Rural vs Urban")
plt.ylabel("Unemployment Rate (%)")
plt.xlabel("")


# ---------- 5. Unemployment Trend Over Time ----------
monthly = df1.groupby("Date")["Unemployment_Rate"].mean()

plt.figure(figsize=(11, 5))
plt.plot(monthly.index, monthly.values, marker="o", color="steelblue", linewidth=2)
plt.axvline(pd.Timestamp("2020-03-25"), color="red", linestyle="--", label="Lockdown begins (25 Mar 2020)")
plt.title("Average Unemployment Rate in India, Month by Month")
plt.ylabel("Unemployment Rate (%)")
plt.xlabel("Month")
plt.xticks(monthly.index, [d.strftime("%b %Y") for d in monthly.index], rotation=45)
plt.legend()
plt.tight_layout()
print(monthly.round(2))


# ---------- 6. Impact of Covid-19 ----------
before = df1[df1["Date"] < "2020-03-01"]["Unemployment_Rate"].mean()
during = df1[df1["Date"] >= "2020-03-01"]["Unemployment_Rate"].mean()
peak_month = monthly.idxmax()

print(f"Average before Covid-19 (May 2019 - Feb 2020): {before:.2f}%")
print(f"Average during Covid-19 (Mar - Jun 2020):      {during:.2f}%")
print(f"Peak month: {peak_month.strftime('%B %Y')} at {monthly.max():.2f}%")

plt.figure(figsize=(5, 4))
sns.barplot(x=["Before Covid-19", "During Covid-19"], y=[before, during],
            palette=["steelblue", "indianred"], hue=["a", "b"], legend=False)
plt.title("Average Unemployment Rate Before vs During Covid-19")
plt.ylabel("Unemployment Rate (%)")


# ---------- 6.1 Rural vs Urban during the lockdown ----------
area_month = df1.groupby(["Date", "Area"])["Unemployment_Rate"].mean().unstack()

plt.figure(figsize=(11, 5))
plt.plot(area_month.index, area_month["Rural"], marker="o", color="seagreen", label="Rural")
plt.plot(area_month.index, area_month["Urban"], marker="o", color="indianred", label="Urban")
plt.axvline(pd.Timestamp("2020-03-25"), color="grey", linestyle="--", label="Lockdown begins")
plt.title("Unemployment Rate: Rural vs Urban Over Time")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(area_month.index, [d.strftime("%b %Y") for d in area_month.index], rotation=45)
plt.legend()
plt.tight_layout()
print(area_month.round(1).loc["2020-02-29":"2020-06-30"])


# ---------- 6.2 Which states were hit hardest? ----------
april = df1[df1["Date"] == "2020-04-30"].groupby("Region")["Unemployment_Rate"].mean()
pre = df1[df1["Date"] < "2020-03-01"].groupby("Region")["Unemployment_Rate"].mean()

compare = pd.DataFrame({"Before Covid-19": pre, "April 2020": april}).dropna()
top10 = compare.sort_values("April 2020", ascending=False).head(10)

top10.plot(kind="barh", figsize=(10, 6), color=["steelblue", "indianred"])
plt.gca().invert_yaxis()
plt.title("Top 10 States by Unemployment Rate in April 2020")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("")
print(top10.round(1))


# ---------- 6.3 Recovery after the lockdown (January to October 2020) ----------
monthly2 = df2.groupby("Date")["Unemployment_Rate"].mean()

plt.figure(figsize=(10, 5))
plt.plot(monthly2.index, monthly2.values, marker="o", color="darkorange", linewidth=2)
plt.axvline(pd.Timestamp("2020-03-25"), color="red", linestyle="--", label="Lockdown begins")
plt.title("Unemployment Rate in 2020: Lockdown and Recovery")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(monthly2.index, [d.strftime("%b %Y") for d in monthly2.index], rotation=45)
plt.legend()
plt.tight_layout()
print(monthly2.round(2))


# ---------- 7.1 Unemployment by region (2020) ----------
zone_avg = df2.groupby("Zone")["Unemployment_Rate"].mean().sort_values(ascending=False)
print(zone_avg.round(1))

plt.figure(figsize=(7, 4))
sns.barplot(x=zone_avg.index, y=zone_avg.values, color="steelblue")
plt.title("Average Unemployment Rate by Region (Jan - Oct 2020)")
plt.ylabel("Unemployment Rate (%)")
plt.xlabel("")


# ---------- 7.2 Region and month heatmap ----------
heat = df2.pivot_table(index="Zone", columns=df2["Date"].dt.strftime("%b"),
                       values="Unemployment_Rate", aggfunc="mean")
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
heat = heat[month_order]

plt.figure(figsize=(11, 4))
sns.heatmap(heat, annot=True, fmt=".1f", cmap="YlOrRd")
plt.title("Average Unemployment Rate (%) by Region and Month, 2020")
plt.ylabel("")
plt.xlabel("")


# ---------- 7.3 Seasonal pattern ----------
normal = df1[df1["Date"] < "2020-03-01"]
seasonal = normal.groupby(normal["Date"].dt.strftime("%b %Y"), sort=False)["Unemployment_Rate"].mean()

plt.figure(figsize=(10, 4))
plt.bar(seasonal.index, seasonal.values, color="teal")
plt.title("Average Unemployment Rate Before Covid-19 (May 2019 - Feb 2020)")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.ylim(0, 12)
plt.tight_layout()
print("Lowest month: ", seasonal.idxmin(), round(seasonal.min(), 2))
print("Highest month:", seasonal.idxmax(), round(seasonal.max(), 2))

plt.show()
