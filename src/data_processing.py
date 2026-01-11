import pandas as pd
import numpy as np
#loading the data
def load_raw_data(path="../data/raw/housing.csv"):
    return pd.read_csv(path)
#this functions cleans the housing dataset of california
def clean_data(df):
    df=df.copy()
    df["total_bedrooms"] = df["total_bedrooms"].fillna(df['total_bedrooms'].mean())
    df = df[df['median_house_value'] < 500000]
    df['ocean_proximity'] = df['ocean_proximity'].astype('category')
    df['ocean_proximity_cat'] = df['ocean_proximity'].cat.codes
    df["population_of_households"] = df['population'] / df['households']
    df['rooms_per_household'] = df['total_rooms'] / df['households']
    df.to_csv("../data/processed/housing_cleaned.csv", index=False)
    return df
def save_cleaned_data(df, path="../data/processed/housing_cleaned.csv"):
    df.to_csv(path, index=False)