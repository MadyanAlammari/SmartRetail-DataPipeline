import pandas as pd


def validate_data(datasets):

    print("\nStarting Validation...\n")

    for name, df in datasets.items():

        print(f"{name}")

        print(f"Rows : {df.shape[0]}")

        print(f"Columns : {df.shape[1]}")

        print(f"Missing Values :")

        print(df.isnull().sum())

        print("-" * 40)