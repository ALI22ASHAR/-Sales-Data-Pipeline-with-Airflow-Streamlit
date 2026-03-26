import pandas as pd

def transform_data():
#     # df = pd.read_csv('data/raw/data.csv', encoding='latin-1')
#     # df.to_csv('data/processed/transformed_data.csv', encoding='latin-1', index=False)
    df1 = pd.read_csv('data/raw/data.csv', encoding='latin-1')
    
#     # Printing information about the DataFrame
    print(df1.info())
    print(df1.describe())

#     # Dropping unnecessary columns
    df1 = df1.drop(columns=['Row ID']) 
    
    df1['Order Date'] = pd.to_datetime(df1['Order Date'])
    df1['Ship Date'] = pd.to_datetime(df1['Ship Date'])
    
#     # converting data types of columns to appropriate types

    df1['Sales'] = df1['Sales'].astype(int)
    df1['Profit'] = df1['Profit'].astype(int)
    df1['Discount'] = df1['Discount'].astype(int)

#     # Feature engineering: creating new columns based on existing data
    df1['Price'] = df1['Sales'] / df1['Quantity']
    df1['Price'] = df1['Price'].astype(int)

    df1['Revenue'] = df1['Price'] * df1['Quantity'] 
#    # Example of creating a new column for price before discount
    print(df1.head())
    
    df1.to_csv('data/processed/transformed_data.csv', encoding='latin-1', index=False)

if __name__ == "__main__":
    transform_data()
