import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Mall_Customers.csv")

plt.hist(df["Age"], bins=10)

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")

plt.show()