import pandas as pd
import matplotlib.pyplot as plt

# Dataset load karo
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_451027.csv", skiprows=4)

# Sirf Country Name aur 2024 population lo
top10 = df[["Country Name", "2024"]].copy()

# Population ko numeric banao
top10["2024"] = pd.to_numeric(top10["2024"], errors="coerce")

# Missing values hatao
top10 = top10.dropna()

# Aggregate regions aur groups hatao
exclude = [
    "World",
    "IDA & IBRD total",
    "IBRD only",
    "IDA total",
    "Middle income",
    "Low & middle income",
    "Upper middle income",
    "Lower middle income",
    "East Asia & Pacific",
    "Late-demographic dividend",
    "Early-demographic dividend",
    "OECD members",
    "European Union",
    "North America",
    "South Asia",
    "Sub-Saharan Africa",
    "East Asia & Pacific (excluding high income)",
    "Europe & Central Asia",
    "Latin America & Caribbean"
]

top10 = top10[~top10["Country Name"].isin(exclude)]

# Top 10 countries
top10 = top10.sort_values(by="2024", ascending=False).head(10)

# Bar Chart
plt.figure(figsize=(12,6))
plt.bar(top10["Country Name"], top10["2024"], color="steelblue")

plt.title("Top 10 Most Populous Countries (2024)")
plt.xlabel("Country")
plt.ylabel("Population")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()

# Image save karo
plt.savefig("task1_output.png")

# Graph show karo
plt.show()