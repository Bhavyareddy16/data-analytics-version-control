# sample data cleaning script
import pandas as pd

def load_and_clean(path='data/sample.csv'):
    df = pd.read_csv(path)
    df = df.dropna()
    df.columns = [c.strip().lower() for c in df.columns]
    return df

if __name__ == "__main__":
    print("Sample cleaning script")
