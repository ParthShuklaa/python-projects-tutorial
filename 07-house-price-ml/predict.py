"""
Use the saved model to predict the price of a new house.
Run train.py first.
"""

import joblib
import pandas as pd

bundle = joblib.load("house_price_model.joblib")
model, features = bundle["model"], bundle["features"]

# Change these values to describe a different house (California Housing feature meanings)
new_house = {
    "MedInc": 5.0,        # median income in the block, in $10,000s
    "HouseAge": 20,       # median house age in years
    "AveRooms": 6.0,      # average rooms per household
    "AveBedrms": 1.0,     # average bedrooms per household
    "Population": 1200,   # people in the block
    "AveOccup": 3.0,      # average people per household
    "Latitude": 34.05,    # Los Angeles area
    "Longitude": -118.25,
}

X_new = pd.DataFrame([new_house])[features]
price = model.predict(X_new)[0] * 100_000
print(f"Predicted median house value: ${price:,.0f}")
