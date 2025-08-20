import shap
import numpy as np

def explain_score(model, issuer_id):
    explanation = {
        "Debt Ratio": 0.4,
        "Liquidity Ratio": 0.3,
        "News Sentiment": 0.3
    }
    return explanation
