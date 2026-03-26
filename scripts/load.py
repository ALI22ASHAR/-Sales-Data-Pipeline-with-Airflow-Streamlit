import pandas as pd
import sqlite3

def load_data():
    df2 = pd.read_csv('data/processed/transformed_data.csv', encoding='latin-1')
    
    conn = sqlite3.connect('database/sales_data.db')
    df2.to_sql('sales', conn, if_exists='replace', index=False) 
    conn.close()


if __name__ == "__main__":
    load_data()