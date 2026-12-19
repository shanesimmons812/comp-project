
# Helper functions for the SDSS17 Stellar Classification Project

import os
import pandas as pd
import kagglehub

from sklearn.model_selection import train_test_split


# Function to download and load the SDSS17 dataset
def get_data():

    # Download the dataset from Kaggle
    path = kagglehub.dataset_download(
        "fedesoriano/stellar-classification-dataset-sdss17"
    )

    # Search for the CSV file
    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith(".csv"):

                csv_file = os.path.join(root, file)

                # Load the dataset into a DataFrame
                return pd.read_csv(csv_file)

    raise FileNotFoundError("No CSV file found")


# Function to split the dataset into training and testing data
def datasplit_train_test(X, y):

    # Split into 80% training and 20% testing
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    return X_train, X_test, y_train, y_test


# Function to create a balanced dataset
def balance_data(df):

    # Find the number of observations in the smallest class
    min_count = df["class"].value_counts().min()

    # Randomly select equal numbers from each class
    balanced_df = pd.concat([
        group.sample(n=min_count, random_state=42)
        for _, group in df.groupby("class")
    ])

    return balanced_df
