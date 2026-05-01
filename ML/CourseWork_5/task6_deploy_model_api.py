from flask import Flask, request, jsonify
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

app = Flask(__name__)
data = pd.read_csv("football_data.csv")
data = data.dropna(subset=['market_value'])

label_cols = ['club', 'position', 'nationality']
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


model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

preds = model.predict(X_test_scaled)
r2 = r2_score(y_test, preds)
print("Model trained successfully! R2 Score:", round(r2, 3))

@app.route('/')
def home():
    return "Football Player Market Value Prediction API"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        input_data = request.get_json()

        df = pd.DataFrame([input_data])

        for col in label_cols:
            if col in df.columns:
                df[col] = df[col].astype('category').cat.codes

        df_scaled = scaler.transform(df)

        prediction = model.predict(df_scaled)[0]

        return jsonify({'predicted_market_value': round(float(prediction), 2)})
    except Exception as e:
        return jsonify({'error': str(e)})


if __name__ == '__main__':
    app.run(debug=True)
