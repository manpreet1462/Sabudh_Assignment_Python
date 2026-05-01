import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LinearRegression, Lasso, Ridge
from sklearn.neighbors import KNeighborsRegressor
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import r2_score, mean_absolute_error

data = pd.read_csv("football_data.csv")   # i did converted the pdf data to .csv for easy handling
print("Dataset loaded successfully!\n")

data = data.dropna(subset=['market_value'])

label_cols = ['name', 'club', 'position', 'nationality']
for col in label_cols:
    if col in data.columns:
        le = LabelEncoder()
        data[col] = le.fit_transform(data[col].astype(str))

X = data.drop(columns=['market_value'])
y = data['market_value']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

models = {
    "Linear Regression": LinearRegression(),
    "Lasso Regression": Lasso(alpha=0.1),
    "Ridge Regression": Ridge(alpha=1),
    "KNN Regression": KNeighborsRegressor(n_neighbors=5),
    "SVR": SVR(kernel='rbf'),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(random_state=42, n_estimators=100),
    "Gradient Boosting": GradientBoostingRegressor(random_state=42)
}

print("Model Performance:\n")
results = []

for name, model in models.items():
    if name in ["Linear Regression", "Lasso Regression", "Ridge Regression"]:
        model.fit(X_train_scaled, y_train)
        preds = model.predict(X_test_scaled)
    elif name in ["SVR", "KNN Regression"]:
        model.fit(X_train_scaled, y_train)
        preds = model.predict(X_test_scaled)
    else:
        model.fit(X_train, y_train)
        preds = model.predict(X_test)

    r2 = r2_score(y_test, preds)
    mae = mean_absolute_error(y_test, preds)
    results.append((name, round(r2, 3), round(mae, 3)))
    print(f"{name:20s} --> R2 Score: {r2:.3f}, MAE: {mae:.3f}")

best_model = max(results, key=lambda x: x[1])
print("\nBest Model Based on R2 Score:")
print(f"{best_model[0]} (R2 = {best_model[1]})")

