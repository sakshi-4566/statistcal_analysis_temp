import pandas as pd

def load_data(file_path):
    """
    Load temperature and humidity data from a CSV file.
    """
    data = pd.read_csv(file_path)

    return data


def clean_data(data):
    """
    Remove missing values from the dataset.
    """
    data = data.dropna()

    return data
