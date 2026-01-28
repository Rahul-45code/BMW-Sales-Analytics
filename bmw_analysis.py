import pandas as pd
import matplotlib.pyplot as plt

# Load BMW data
df = pd.read_csv("bmw.csv")

# Create Profit column (15% margin)
df["profit"] = df["price"] * 0.15

# Show basic info
print("Total cars:", len(df))
print("Total profit:", df["profit"].sum())

# Profit by Model
model_profit = df.groupby("model")["profit"].sum().sort_values(ascending=False)
print("\nTop BMW Models by Profit:")
print(model_profit)

# Plot Model vs Profit
model_profit.plot(kind="bar", title="BMW Model vs Profit")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()
