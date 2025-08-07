# 📌 Importing required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import requests

# ✅ Task 1: Create NumPy array and calculate the mean
numbers = np.arange(1, 11)
mean_value = np.mean(numbers)
print("Task 1: Mean of numbers 1 to 10 is:", mean_value)

# ✅ Task 2: Use custom dataset instead of seaborn
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 40, 28],
    'Salary': [50000, 60000, 55000, 70000, 52000]
}
df = pd.DataFrame(data)
print("\nTask 2: Summary statistics for custom dataset:")
print(df.describe())

# ✅ Task 3: Fetch data from a public API
response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")

if response.status_code == 200:
    data = response.json()
    bitcoin_price = data['bpi']['USD']['rate']
    print("\nTask 3: Current Bitcoin Price in USD:", bitcoin_price)
else:
    print("\nTask 3: Failed to fetch Bitcoin price. Status code:", response.status_code)

# ✅ Task 4: Plot a simple line graph using matplotlib
x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

plt.plot(x, y, marker='o')
plt.title("Task 4: Simple Line Graph")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()
