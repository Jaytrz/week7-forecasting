import numpy as np
import matplotlib.pyplot as plt
 
rng = np.random.default_rng(42)     # fixed seed so your numbers match mine
DAYS = 365
 
day    = np.arange(DAYS)
trend  = 100 + 0.15 * day                    # slow steady growth over the year
weekly = 20 * np.sin(2 * np.pi * day / 7)    # busy midweek, quiet at weekends
noise  = rng.normal(0, 8, DAYS)              # randomness nothing can predict
 
volume = trend + weekly + noise
 
# Train on the first 300 days, hold back the last 65 to test on.
# The model never sees the test days while it is learning.
split = 300
train, test = volume[:split], volume[split:]

# Plot the entire year
plt.figure(figsize=(12, 5))
plt.plot(day, volume, label="Daily Order Volume")
plt.title("Daily Order Volume Over 365 Days")
plt.xlabel("Day")
plt.ylabel("Order Volume")
plt.legend()
plt.grid(True)
plt.show()

# Plot the first 30 days
plt.figure(figsize=(12, 5))
plt.plot(day[:30], volume[:30], marker="o")
plt.title("Daily Order Volume During the First 30 Days")
plt.xlabel("Day")
plt.ylabel("Order Volume")
plt.grid(True)
plt.show()

# MAE scoring function
def mae(actual, predicted):
    """Mean absolute error - on average, how many orders were we off by?"""
    return np.mean(np.abs(np.asarray(actual) - np.asarray(predicted)))

# Predict the training average for every test day
average_pred = np.full(len(test), np.mean(train))
average_mae = mae(test, average_pred)

# Predict tomorrow using today's actual order volume
naive_pred = volume[split-1:-1]
naive_mae = mae(test, naive_pred)

# Predict using the same weekday from the previous week
seasonal_pred = volume[split-7:-7]
seasonal_mae = mae(test, seasonal_pred)

# Display all three results
print("\nMAE RESULTS")
print("-------------------------")
print(f"Average MAE: {average_mae:.2f}")
print(f"Naive MAE: {naive_mae:.2f}")
print(f"Seasonal Naive MAE: {seasonal_mae:.2f}")

# Fit a straight line through the training data
coef = np.polyfit(day[:split], train, 1)

# Predict order volume for the 65 test days
linreg = np.polyval(coef, day[split:])

# Calculate the mean absolute error
linreg_mae = mae(test, linreg)

# Display the results
print("\nLR MAE RESULTS")
print("-------------------------")
print(f"Linear Regression MAE: {linreg_mae:.2f}")

# Compare all four methods
print("\nALL MODEL RESULTS")
print("-------------------------")
print(f"Average: {average_mae:.2f}")
print(f"Naive: {naive_mae:.2f}")
print(f"Seasonal Naive: {seasonal_mae:.2f}")
print(f"Linear Regression: {linreg_mae:.2f}")

# Create training features with day number and weekday information
X = np.column_stack(
    [day[:split]] +
    [(day[:split] % 7 == k).astype(float) for k in range(7)]
)

# Train the regression model
beta, *_ = np.linalg.lstsq(X, train, rcond=None)

# Create test features
Xt = np.column_stack(
    [day[split:]] +
    [(day[split:] % 7 == k).astype(float) for k in range(7)]
)

# Predict order volume
better = Xt @ beta

# Calculate MAE
better_mae = mae(test, better)

print("\nWR MAE RESULTS")
print("-------------------------")
print(f"Weekday Regression MAE: {better_mae:.2f}")