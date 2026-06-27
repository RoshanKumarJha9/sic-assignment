import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("datafile.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Keep only Total data
df = df[df["Area"] == "Total"]

# Select required columns
df = df[[
    "States/UTs",
    "Women (age 15-49 years) who are overweight or obese (BMI ≥25.0 kg/m2)21 (%)",
    "Men (age 15-49 years) who are overweight or obese (BMI ≥25.0 kg/m2) (%)",
    "Children age 6-59 months who are anaemic (<11.0 g/dl)22 (%)",
    "All women age 15-49 years who are anaemic22 (%)",
    "Women age 15 years and above wih high or very high (>140 mg/dl) Blood sugar level or taking medicine to control blood sugar level23 (%)",
    "Men age 15 years and above wih high or very high (>140 mg/dl) Blood sugar level  or taking medicine to control blood sugar level23 (%)",
    "Women age 15 years and above wih Elevated blood pressure (Systolic ≥140 mm of Hg and/or Diastolic ≥90 mm of Hg) or taking medicine to control blood pressure (%)",
    "Men age 15 years and above wih Elevated blood pressure (Systolic ≥140 mm of Hg and/or Diastolic ≥90 mm of Hg) or taking medicine to control blood pressure (%)"
]]

# Rename columns
df.columns = [
    "State",
    "Obesity_Women",
    "Obesity_Men",
    "Anaemia_Children",
    "Anaemia_Women",
    "BloodSugar_Women",
    "BloodSugar_Men",
    "Hypertension_Women",
    "Hypertension_Men"
]

# Convert to numeric
for col in df.columns[1:]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove missing values
df = df.dropna()

# Create Gender Obesity Gap
df["Gender_Obesity_Gap"] = df["Obesity_Women"] - df["Obesity_Men"]

print("\nProcessed Dataset:\n")
print(df.head())

# -----------------------------
# Correlation Matrix
# -----------------------------
correlation = df.corr(numeric_only=True)

print("\nCorrelation Matrix:\n")
print(correlation)

plt.figure(figsize=(10,8))
plt.imshow(correlation, cmap="coolwarm", aspect="auto")
plt.colorbar()

plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=90)
plt.yticks(range(len(correlation.columns)), correlation.columns)

plt.title("Correlation Matrix")
plt.tight_layout()
plt.show()

# -----------------------------
# Top 10 Hypertension Bar Chart
# -----------------------------
top10 = df.sort_values(
    by="Hypertension_Women",
    ascending=False
).head(10)

x = range(len(top10))

plt.figure(figsize=(12,6))

plt.bar(
    [i-0.2 for i in x],
    top10["Hypertension_Women"],
    width=0.4,
    label="Women"
)

plt.bar(
    [i+0.2 for i in x],
    top10["Hypertension_Men"],
    width=0.4,
    label="Men"
)

plt.xticks(x, top10["State"], rotation=90)
plt.ylabel("Hypertension (%)")
plt.xlabel("States")
plt.title("Top 10 States with Highest Hypertension")
plt.legend()

plt.tight_layout()
plt.show()

# -----------------------------
# Scatter Plot
# -----------------------------
plt.figure(figsize=(10,7))

plt.scatter(
    df["Anaemia_Women"],
    df["Obesity_Women"]
)

for i in range(len(df)):
    plt.text(
        df["Anaemia_Women"].iloc[i],
        df["Obesity_Women"].iloc[i],
        df["State"].iloc[i][:3],
        fontsize=8
    )

plt.xlabel("Anaemia in Women (%)")
plt.ylabel("Obesity in Women (%)")
plt.title("Anaemia vs Obesity (Women)")
plt.grid(True)

plt.tight_layout()
plt.show()

# Save processed data
df.to_csv("processed_dataset.csv", index=False)

print("\nProcessed dataset saved as processed_dataset.csv")

import folium

# Create India map
india_map = folium.Map(
    location=[20.5937, 78.9629],
    zoom_start=5
)

# Choropleth Map
folium.Choropleth(
    geo_data="india_states.geojson",
    name="choropleth",
    data=df,
    columns=["State", "Obesity_Women"],
    key_on="feature.properties.ST_NM",
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Women Obesity (%)"
).add_to(india_map)

# State capital coordinates
capital_coordinates = {
    "Andhra Pradesh": [16.5062, 80.6480],
    "Arunachal Pradesh": [27.0844, 93.6053],
    "Assam": [26.1445, 91.7362],
    "Bihar": [25.5941, 85.1376],
    "Chhattisgarh": [21.2514, 81.6296],
    "Goa": [15.4909, 73.8278],
    "Gujarat": [23.2156, 72.6369],
    "Haryana": [30.7333, 76.7794],
    "Himachal Pradesh": [31.1048, 77.1734],
    "Jharkhand": [23.3441, 85.3096],
    "Karnataka": [12.9716, 77.5946],
    "Kerala": [8.5241, 76.9366],
    "Madhya Pradesh": [23.2599, 77.4126],
    "Maharashtra": [19.0760, 72.8777],
    "Manipur": [24.8170, 93.9368],
    "Meghalaya": [25.5788, 91.8933],
    "Mizoram": [23.7271, 92.7176],
    "Nagaland": [25.6751, 94.1086],
    "Odisha": [20.2961, 85.8245],
    "Punjab": [30.7333, 76.7794],
    "Rajasthan": [26.9124, 75.7873]
}
# Remaining state capitals
capital_coordinates.update({
    "Sikkim": [27.3389, 88.6065],
    "Tamil Nadu": [13.0827, 80.2707],
    "Telangana": [17.3850, 78.4867],
    "Tripura": [23.8315, 91.2868],
    "Uttar Pradesh": [26.8467, 80.9462],
    "Uttarakhand": [30.3165, 78.0322],
    "West Bengal": [22.5726, 88.3639],
    "Andaman & Nicobar Islands": [11.6234, 92.7265],
    "Chandigarh": [30.7333, 76.7794],
    "Dadra & Nagar Haveli and Daman & Diu": [20.3974, 72.8328],
    "Delhi": [28.6139, 77.2090],
    "Jammu & Kashmir": [34.0837, 74.7973],
    "Ladakh": [34.1526, 77.5771],
    "Lakshadweep": [10.5667, 72.6417],
    "Puducherry": [11.9416, 79.8083]
})

# Add markers
for _, row in df.iterrows():

    state = row["State"]

    if state in capital_coordinates:

        popup = f"""
        <b>{state}</b><br>
        High Blood Sugar (Men): {row['BloodSugar_Men']}%<br>
        High Blood Sugar (Women): {row['BloodSugar_Women']}%<br>
        Anaemia (Women): {row['Anaemia_Women']}%<br>
        Anaemia (Children): {row['Anaemia_Children']}%
        """

        folium.CircleMarker(
            location=capital_coordinates[state],
            radius=6,
            popup=popup,
            color="blue",
            fill=True,
            fill_color="blue",
            fill_opacity=0.7
        ).add_to(india_map)

# Save map
india_map.save("india_health_dashboard.html")

print("\nMap created successfully!")
print("Open india_health_dashboard.html in your browser.")