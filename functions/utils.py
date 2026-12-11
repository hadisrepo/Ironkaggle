import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.model_selection import train_test_split

def clean_data(dataset):
    dataset = dataset.drop(columns=["Unnamed: 0", "state_holiday", "date"])
    return dataset