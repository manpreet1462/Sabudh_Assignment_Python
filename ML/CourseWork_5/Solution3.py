import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import Ridge, Lasso
from sklearn.metrics import r2_score, mean_absolute_error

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

param_grids = {
    "RandomForest": {
        "model": RandomForestRegressor(random_state=42),
        "params": {
            "n_estimators": [100, 200, 300],
            "max_depth": [None, 10, 20],
            "min_samples_split": [2, 5, 10]
        }
    },
    "GradientBoosting": {
        "model": GradientBoostingRegressor(random_state=42),
        "params": {
            "n_estimators": [100, 200],
            "learning_rate": [0.05, 0.1, 0.2],
            "max_depth": [2, 3, 4]
        }
    },
    "Ridge": {
        "model": Ridge(),
        "params": {
            "alpha": [0.1, 1.0, 10.0]
        }
    },
    "Lasso": {
        "model": Lasso(),
        "params": {
            "alpha": [0.001, 0.01, 0.1, 1.0]
        }
    }
}

best_models = []

for name, mp in param_grids.items():
    print(f"\nTuning {name}...")
    grid = GridSearchCV(mp["model"], mp["params"], cv=3, scoring='r2', n_jobs=-1)
    if name in ["Ridge", "Lasso"]:
        grid.fit(X_train_scaled, y_train)
    else:
        grid.fit(X_train, y_train)
    print(f"Best parameters for {name}: {grid.best_params_}")
    preds = grid.predict(X_test_scaled if name in ["Ridge", "Lasso"] else X_test)
    r2 = r2_score(y_test, preds)
    mae = mean_absolute_error(y_test, preds)
    print(f"{name} --> R2 Score: {r2:.3f}, MAE: {mae:.3f}")
    best_models.append((name, grid.best_estimator_, r2))

best_model_info = max(best_models, key=lambda x: x[2])
best_name, best_model, best_score = best_model_info


print(f"🏆 Best Model: {best_name}")
print(f"R2 Score: {best_score:.3f}")
print(f"Model Details: {best_model}")
