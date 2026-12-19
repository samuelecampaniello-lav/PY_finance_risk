"""
MACHINE LEARNING MODELS

Catalogue of scikit-learn models, all with the same interface:
model.fit(X_train, y_train) and model.predict(X_test).
Start simple: a model that does not beat a baseline is not worth keeping.
"""
from   sklearn.ensemble      import RandomForestRegressor
from   sklearn.linear_model  import Ridge
from   sklearn.pipeline      import make_pipeline
from   sklearn.preprocessing import StandardScaler
from   mylib.config          import SEED


# Returns a dict {name: model}, ready to be fitted
def make_models(seed:int = SEED) -> dict:
    return {
        # Linear model with shrinkage; the scaler puts all features on the same scale
        "ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),

        # Many decision trees; min_samples_leaf keeps the trees from memorizing noise
        "random_forest": RandomForestRegressor(
            n_estimators=200, min_samples_leaf=20, random_state=seed, n_jobs=-1
        ),
    }
