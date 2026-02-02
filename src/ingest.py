import pandas as pd

def ingest_csv(path):
    return pd.read_csv(path, encoding="ISO-8859-1")
