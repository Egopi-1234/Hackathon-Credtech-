import pickle
import pandas as pd
import numpy as np

def load_model():
    try:
        with open("models/credit_model.pkl", "rb") as f:
            model = pickle.load(f)
        return model
    except:
        return None

def predict_score(model, issuer_id):
    features = np.random.rand(1, 10)
    if model:
        score = model.predict(features)[0]
    else:
        score = float(np.random.randint(50, 100))
    return score
