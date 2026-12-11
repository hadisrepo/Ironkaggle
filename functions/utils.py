import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.model_selection import train_test_split


def clean_data(dataset):
    dataset = dataset.drop(columns=[dataset.columns[0], "state_holiday"])
    return dataset

def change_date_format(dataset):
    dataset["date"] = pd.to_datetime(dataset["date"], format="mixed", dayfirst=True, errors="coerce")
    #dataset["date"] = dataset["date"].dt.strftime("%d/%m/%Y")
    return dataset


def handle_date(dataset):
    dataset["date"] = pd.to_datetime(dataset["date"])
    dataset["month"] = dataset["date"].dt.month
    dataset["year"] = dataset["date"].dt.year
    dataset["day_of_year"] = dataset["date"].dt.dayofyear
    dataset = dataset.drop(columns=["date"])
    return dataset