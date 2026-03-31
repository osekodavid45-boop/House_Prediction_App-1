# random_forest_train.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import LabelEncoder
import joblib

# -------------------------------
# Step 1: Load dataset
# -------------------------------
data = pd.read_csv('kenya_affordable_housing.csv')

# Clean column names (removes spaces issues)
data.columns = data.columns.str.strip()

print("Columns in dataset:", data.columns)

# -------------------------------
# Step 2: Encode categorical data (location)
# -------------------------------
le = LabelEncoder()
data['location'] = le.fit_transform(data['location'])

# -------------------------------
# Step 3: Define features and target
# -------------------------------
X = data[['floor_area', 'bedrooms', 'location', 'distance_to_cbd']]
y = data['price']

# -------------------------------
# Step 4: Split data
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------------
# Step 5: Train model
# -------------------------------
rf_model = RandomForestRegressor(
    n_estimators=100,
    max_depth=None,
    random_state=42
)

rf_model.fit(X_train, y_train)

# -------------------------------
# Step 6: Evaluate model
# -------------------------------
y_pred = rf_model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Mean Squared Error: {mse}")
print(f"R^2 Score: {r2}")

# -------------------------------
# Step 7: Save model + encoder
# -------------------------------
joblib.dump(rf_model, 'random_forest_model.pkl')
joblib.dump(le, 'label_encoder.pkl')

print("Model saved as 'random_forest_model.pkl'")
print("Encoder saved as 'label_encoder.pkl'")