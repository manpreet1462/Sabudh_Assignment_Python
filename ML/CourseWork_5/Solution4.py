import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import Ridge, Lasso, LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

data = pd.read_csv("football_data.csv")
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
    "Ridge Regression": Ridge(alpha=1.0),
    "Lasso Regression": Lasso(alpha=0.01),
    "Support Vector Regressor": SVR(kernel='rbf'),
    "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42),
    "Gradient Boosting": GradientBoostingRegressor(n_estimators=200, random_state=42)
}

kfold = KFold(n_splits=5, shuffle=True, random_state=42)
results = []

print("Performing model selection using cross-validation...\n")

for name, model in models.items():
    if name in ["Linear Regression", "Ridge Regression", "Lasso Regression", "Support Vector Regressor"]:
        cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=kfold, scoring='r2')
        model.fit(X_train_scaled, y_train)
        preds = model.predict(X_test_scaled)
    else:
        cv_scores = cross_val_score(model, X_train, y_train, cv=kfold, scoring='r2')
        model.fit(X_train, y_train)
        preds = model.predict(X_test)

    r2 = r2_score(y_test, preds)
    mae = mean_absolute_error(y_test, preds)
    rmse = np.sqrt(mean_squared_error(y_test, preds))
    mean_cv = cv_scores.mean()

    results.append((name, round(mean_cv, 3), round(r2, 3), round(mae, 3), round(rmse, 3)))

    print(f"{name:25s} | CV R2: {mean_cv:.3f} | Test R2: {r2:.3f} | MAE: {mae:.3f} | RMSE: {rmse:.3f}")

best_model = max(results, key=lambda x: x[1])
print("\n===============================")
print(f"🏆 Best Model based on Cross-Validation: {best_model[0]}")
print(f"Average CV R2 Score: {best_model[1]}")
print("===============================")

summary = pd.DataFrame(results, columns=["Model", "CV_R2", "Test_R2", "MAE", "RMSE"])
print("\nModel Comparison Table:")
print(summary)
