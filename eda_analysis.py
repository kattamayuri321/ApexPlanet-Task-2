import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset/cleaned_titanic.csv")

print("Summary Statistics")
print(df.describe())

# Age Distribution
plt.figure(figsize=(6,4))
plt.hist(df["Age"])
plt.title("Age Distribution")
plt.savefig("visuals/age_histogram.png")
plt.close()

# Survival Distribution
plt.figure(figsize=(6,4))
sns.countplot(x="Survived", data=df)
plt.title("Survival Distribution")
plt.savefig("visuals/survival_barplot.png")
plt.close()

# Fare Boxplot
plt.figure(figsize=(6,4))
sns.boxplot(y=df["Fare"])
plt.title("Fare Distribution")
plt.savefig("visuals/fare_boxplot.png")
plt.close()

# Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.select_dtypes(include='number').corr(),
            annot=True)
plt.title("Correlation Heatmap")
plt.savefig("visuals/correlation_heatmap.png")
plt.close()

# Age vs Fare
plt.figure(figsize=(6,4))
sns.scatterplot(x="Age", y="Fare", data=df)
plt.title("Age vs Fare")
plt.savefig("visuals/scatter_plot.png")
plt.close()

print("EDA Completed Successfully!")