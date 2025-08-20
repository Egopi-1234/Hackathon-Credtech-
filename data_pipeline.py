import pandas as pd
import requests

def fetch_structured_data():
    df = pd.read_csv("data/structured.csv")
    return df

def fetch_unstructured_data():
    df = pd.read_csv("data/unstructured.csv")
    return df

def clean_data(df):
    df = df.dropna()
    return df

def feature_engineering(df):
    df['feature1'] = df.iloc[:,0]*0.1
    return df
