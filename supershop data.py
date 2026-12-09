import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("SampleSuperstore.csv")

# Select numerical columns
data = df[['Sales', 'Quantity', 'Discount', 'Profit']]

# Calculate skewness
skew_values = data.skew()

# Display result
print("SKEWNESS VALUES")
print(skew_values)

# Plot skewness chart
plt.figure(figsize=(8, 5))
skew_values.plot(kind='bar', color='skyblue', edgecolor='black')

plt.title("Skewness Analysis")
plt.xlabel("Numerical Columns")
plt.ylabel("Skewness Value")
plt.axhline(y=0, color='red', linestyle='--')
plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()