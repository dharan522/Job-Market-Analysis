import pandas as pd

def load_and_clean(file_path):
    df = pd.read_csv(file_path)
    df.dropna(inplace=True)
    return df
