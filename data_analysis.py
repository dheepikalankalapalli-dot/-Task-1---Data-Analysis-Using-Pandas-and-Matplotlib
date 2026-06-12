import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Iris.csv")

print("Dataset Information")
print(df.head())

print("\nAverage Sepal Length:")
print(df["SepalLengthCm"].mean())

plt.figure(figsize=(6,4))
plt.bar(df.index[:20], df["SepalLengthCm"][:20])
plt.title("Sepal Length Analysis")
plt.xlabel("Samples")
plt.ylabel("Sepal Length")
plt.show()

plt.scatter(df["SepalLengthCm"], df["PetalLengthCm"])
plt.title("Sepal vs Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.show()

print("\nAnalysis Completed Successfully")
