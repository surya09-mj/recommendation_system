#import pandas as pd

#df = pd.read_csv("e commerse.csv/data.csv")
#print(df.head())
import pandas as pd
import numpy as np

def clean_data(file_path):
    df = pd.read_csv("e commerse.csv/data.csv")

    if 'Unnamed: 0' in df.columns:
        df.drop(columns=['Unnamed: 0'], inplace=True)

    df['ID'] = pd.to_numeric(df['ID'], errors='coerce')

    df.dropna(subset=['ID', 'ProdID'], inplace=True)

    df = df[(df['ID'] != 0) & (df['ProdID'] != 0)]

    df.fillna("", inplace=True)

    if 'ImageURL' in df.columns:
        df['ImageURL'] = df['ImageURL'].str.replace('|', '', regex=False)

    df.reset_index(drop=True, inplace=True)

    return df
