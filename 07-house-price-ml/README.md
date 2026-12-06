# 07 · House Price Predictor: machine learning

**Goal:** train a model on the California Housing dataset, compare two algorithms, save the best one and use it to predict a new house's price.

## Step-by-step build

1. **Load the data** into pandas with `fetch_california_housing(as_frame=True)` and explore it with `df.head()` and `df.describe()`.
2. **Split features and target**: `X` = everything except `MedHouseVal`, `y` = `MedHouseVal`.
3. **Train/test split (80/20)**: the model must be judged on rows it has never seen.
4. **Train a baseline**: Linear Regression inside a pipeline with `StandardScaler`.
5. **Train a stronger model**: Random Forest.
6. **Evaluate** with MAE (average error in dollars) and R² (1.0 = perfect).
7. **Save the best model** with `joblib`, then load it in `predict.py` for a new house.
8. **Read feature importance** to see what drives prices.

## Run it

```bash
python train.py
python predict.py
```

```
Linear Regression  MAE = $53,320   R² = 0.576
Random Forest      MAE = $32,754   R² = 0.805
Best model: Random Forest -> saved to house_price_model.joblib
Predicted median house value: $2xx,xxx
```

Your exact numbers may differ slightly. The dataset downloads once (~400 KB). With no internet, the script falls back to a synthetic dataset so the lesson still runs, but those numbers are not real.

## Level up

1. Try `GradientBoostingRegressor` and tune `N_TREES` and `max_depth`.
2. Use 5-fold cross-validation (`cross_val_score`) instead of one split.
3. Wrap `predict.py` in a FastAPI endpoint (project 03) or a Streamlit form (project 04).
