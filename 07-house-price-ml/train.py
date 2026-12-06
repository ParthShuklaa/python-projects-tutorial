"""
Project 07 - House Price Predictor using ML
Learn: pandas, train/test split, feature scaling, regression models, evaluation (MAE, R²),
       saving a model with joblib.

Dataset: California Housing (built into scikit-learn, downloads once ~400 KB).

Run:  python train.py        (trains, compares 2 models, saves the best one)
      python predict.py      (uses the saved model on a new house)
"""

import joblib
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Values you can experiment with
TEST_SIZE = 0.2        # 20% of rows are kept aside for testing
RANDOM_STATE = 42      # same number = same split every run
N_TREES = 100          # more trees = usually better but slower
MODEL_FILE = "house_price_model.joblib"


def synthetic_housing(n=5000, seed=RANDOM_STATE):
    """Offline backup: a made-up dataset with the same columns, used only if the download fails."""
    import numpy as np

    rng = np.random.default_rng(seed)
    df = pd.DataFrame({
        "MedInc": rng.uniform(1, 12, n),
        "HouseAge": rng.integers(1, 52, n),
        "AveRooms": rng.uniform(3, 9, n),
        "AveBedrms": rng.uniform(0.8, 1.5, n),
        "Population": rng.integers(100, 5000, n),
        "AveOccup": rng.uniform(1.5, 5, n),
        "Latitude": rng.uniform(32.5, 42, n),
        "Longitude": rng.uniform(-124, -114, n),
    })
    coast = (df["Longitude"] < -121.5).astype(float)  # pretend coastal homes cost more
    df["MedHouseVal"] = (0.42 * df["MedInc"] + 0.01 * df["HouseAge"] + 0.8 * coast
                         + rng.normal(0, 0.4, n)).clip(0.15, 5.0)
    return df


# 1. Load data into a DataFrame
try:
    df = fetch_california_housing(as_frame=True).frame
except Exception as err:  # no internet? fall back so the lesson still runs
    print(f"Download failed ({type(err).__name__}); using an offline synthetic dataset.\n")
    df = synthetic_housing()
print("Rows, columns:", df.shape)
print(df.head(), "\n")
# Target 'MedHouseVal' is the median house value in units of $100,000

# 2. Split features (X) and target (y)
X = df.drop(columns=["MedHouseVal"])
y = df["MedHouseVal"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
)

# 3. Train two models and compare
models = {
    "Linear Regression": make_pipeline(StandardScaler(), LinearRegression()),
    "Random Forest": RandomForestRegressor(n_estimators=N_TREES, random_state=RANDOM_STATE, n_jobs=-1),
}

results = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, pred)
    r2 = r2_score(y_test, pred)
    results[name] = (mae, r2, model)
    print(f"{name:<18} MAE = ${mae * 100_000:,.0f}   R² = {r2:.3f}")

# 4. Keep the model with the lowest error
best_name = min(results, key=lambda n: results[n][0])
best_model = results[best_name][2]
joblib.dump({"model": best_model, "features": list(X.columns)}, MODEL_FILE)
print(f"\nBest model: {best_name} -> saved to {MODEL_FILE}")

# 5. Which features matter most? (Random Forest only)
rf = results["Random Forest"][2]
importance = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nFeature importance:\n", importance.round(3).to_string())
