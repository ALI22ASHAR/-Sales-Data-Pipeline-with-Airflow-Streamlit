import pandas as pd

def extract_data():
    df = pd.read_csv('data/raw/data.csv', encoding='latin-1')
    print(df.head())

if __name__ == "__main__":
    extract_data()
