# ---------- Cell 1: Import libraries ----------
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

sns.set_style("whitegrid")

# ---------- Cell 2: Load the data ----------
df = pd.read_csv("Advertising.csv", index_col=0)
print(df.head())
print("Shape:", df.shape)
df.info()
print(df.describe().round(2))

# ---------- Cell 3: Clean the data ----------
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().dropna().reset_index(drop=True)
df.to_csv("cleaned_data.csv", index=False)
print("Shape after cleaning:", df.shape)

# ---------- Cell 4: Charts ----------
# Distribution of sales
plt.figure(figsize=(7, 4))
sns.histplot(df["Sales"], bins=20, kde=True, color="steelblue")
plt.title("Distribution of Sales")
plt.show()

# Each ad channel vs sales
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, col in zip(axes, ["TV", "Radio", "Newspaper"]):
    sns.regplot(x=col, y="Sales", data=df, ax=ax, scatter_kws={"alpha": 0.6})
    ax.set_title(f"{col} Spend vs Sales")
plt.tight_layout()
plt.show()

# Correlation heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()

# ---------- Cell 5: Split the data ----------
X = df[["TV", "Radio", "Newspaper"]]
y = df["Sales"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------- Cell 6: Train the models ----------
lr = LinearRegression().fit(X_train, y_train)
rf = RandomForestRegressor(n_estimators=200, random_state=42).fit(X_train, y_train)

lr_pred = lr.predict(X_test)
rf_pred = rf.predict(X_test)

# ---------- Cell 7: Evaluate the models ----------
def scores(name, y_true, y_pred):
    return {
        "Model": name,
        "R2": round(r2_score(y_true, y_pred), 3),
        "MAE": round(mean_absolute_error(y_true, y_pred), 3),
        "RMSE": round(np.sqrt(mean_squared_error(y_true, y_pred)), 3),
    }

results = pd.DataFrame([
    scores("Linear Regression", y_test, lr_pred),
    scores("Random Forest", y_test, rf_pred),
])
print(results)

# Actual vs predicted
fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharex=True, sharey=True)
for ax, pred, title in zip(axes, [lr_pred, rf_pred], ["Linear Regression", "Random Forest"]):
    ax.scatter(y_test, pred, alpha=0.7)
    lims = [y.min(), y.max()]
    ax.plot(lims, lims, color="red", linestyle="--")
    ax.set_title(title)
    ax.set_xlabel("Actual Sales")
    ax.set_ylabel("Predicted Sales")
plt.tight_layout()
plt.show()

# ---------- Cell 8: How ads affect sales ----------
coef = pd.Series(lr.coef_, index=X.columns).round(3)
print("Linear Regression coefficients:\n", coef)

importance = pd.Series(rf.feature_importances_, index=X.columns).sort_values()
plt.figure(figsize=(6, 3.5))
importance.plot(kind="barh", color="teal")
plt.title("Random Forest Feature Importance")
plt.show()

# Predict sales for a new budget
new_budget = pd.DataFrame({"TV": [150], "Radio": [30], "Newspaper": [20]})
print("Predicted sales:", round(lr.predict(new_budget)[0], 2))
