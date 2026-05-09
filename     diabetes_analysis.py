# Diabetes Data Analysis Project
# Libraries: pandas, numpy, matplotlib.pyplot
 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
 
# 1. LOAD DATASET
df = pd.read_csv("diabetes.csv")
print("Dataset loaded!")
print("Rows:", df.shape[0], "| Columns:", df.shape[1])
 
#2. DATASET DESCRIPTION 
print("\nColumn Names:", list(df.columns))
print("\nFirst 5 rows:")
print(df.head())
 
#3. DATA CLEANING 
# Some columns have 0 where it is not possible (e.g. Glucose=0)
# We replace 0 with the column's average value
 
cols_to_fix = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
 
for col in cols_to_fix:
    mean_val = df[col].replace(0, np.nan).mean() #removed the missing values and then calc the mean
    df[col]  = df[col].replace(0, round(mean_val, 1)) #now we replaced with mean value
 
print("\nMissing values after cleaning:", df.isnull().sum().sum())
 
#4. STATISTICAL ANALYSIS 
print("\nBasic Statistics:")
print(df.describe().round(2))
 
diabetic     = df[df["Outcome"] == 1]
non_diabetic = df[df["Outcome"] == 0]
 
print("\nDiabetic patients    :", len(diabetic))
print("Non-diabetic patients:", len(non_diabetic))
print("Average Glucose  - Diabetic:", round(diabetic["Glucose"].mean(), 1),
      "| Non-Diabetic:", round(non_diabetic["Glucose"].mean(), 1))
print("Average BMI      - Diabetic:", round(diabetic["BMI"].mean(), 1),
      "| Non-Diabetic:", round(non_diabetic["BMI"].mean(), 1))
print("Average Age      - Diabetic:", round(diabetic["Age"].mean(), 1),
      "| Non-Diabetic:", round(non_diabetic["Age"].mean(), 1))
 
# 5. VISUALISATIONS
 
#  Graph 1: Pie Chart – Diabetic vs Non-Diabetic 
plt.figure(figsize=(5, 5))
plt.pie([len(non_diabetic), len(diabetic)],
        labels=["No Diabetes", "Diabetes"],
        colors=["#2ECC71", "#E74C3C"],
        autopct="%1.1f%%", startangle=140)
plt.title("Diabetic vs Non-Diabetic Patients")
plt.tight_layout() #It automatically adds the right amount of padding/spacing so everything fits nicely inside the figure.
plt.savefig("graph1_pie.png")
plt.show()
 
#  Graph 2: Bar Chart – Average Glucose, BMI, Age 
features  = ["Glucose", "BMI", "Age"]
avg_diab  = [diabetic[f].mean()     for f in features]
avg_non   = [non_diabetic[f].mean() for f in features]
x = np.arange(len(features))
 
plt.figure(figsize=(7, 5))
plt.bar(x - 0.2, avg_non,  width=0.4, label="No Diabetes", color="#2ECC71") #x - 0.2 → shifts bars slightly to the left so both bars don't sit on top of each other
plt.bar(x + 0.2, avg_diab, width=0.4, label="Diabetes",    color="#E74C3C") #x + 0.2 → shifts bars slightly to the right so both bars don't sit on top of each other
plt.xticks(x, features) #Without this, x-axis would just show 0, 1, 2 instead of the actual feature names
plt.ylabel("Average Value")
plt.title("Average Feature Values by Outcome")
plt.legend() #Shows the colour key — which colour means No Diabetes and which means Diabetes
plt.tight_layout()
plt.savefig("graph2_bar.png")
plt.show()
 
#  Graph 3: Histogram – Glucose Distribution 
plt.figure(figsize=(7, 5))
plt.hist(non_diabetic["Glucose"], bins=20, alpha=0.6,
         color="#2ECC71", label="No Diabetes")
plt.hist(diabetic["Glucose"],     bins=20, alpha=0.6,
         color="#E74C3C", label="Diabetes")
plt.xlabel("Glucose Level")
plt.ylabel("Number of Patients")
plt.title("Glucose Level Distribution")
plt.legend()
plt.tight_layout()
plt.savefig("graph3_histogram.png")
plt.show()
 
# Graph 4: Scatter Plot – Age vs Glucose 
plt.figure(figsize=(7, 5))
plt.scatter(non_diabetic["Age"], non_diabetic["Glucose"],
            alpha=0.5, color="#2ECC71", label="No Diabetes")
plt.scatter(diabetic["Age"],     diabetic["Glucose"],
            alpha=0.5, color="#E74C3C", label="Diabetes")
plt.xlabel("Age")
plt.ylabel("Glucose Level")
plt.title("Age vs Glucose Level")
plt.legend()
plt.tight_layout()
plt.savefig("graph4_scatter.png")
plt.show()
 
#  6. OBSERVATIONS 
print("\nObservations:")
print("1. Diabetic patients have higher average Glucose.")
print("2. Diabetic patients have higher average BMI.")
print("3. Older patients are more likely to be diabetic.")
print("4. About 35% of patients in the dataset are diabetic.")
 
#  7. CONCLUSION 
print("\nConclusion:")
print("Glucose, BMI, and Age are the key factors linked to diabetes.")
print("Higher values in these features increase the chance of diabetes.")
print("Analysis complete.")
 