import pandas as pd
import numpy as np

def calculate_statistics(data):

    results = {}

    for column in ['temperature', 'humidity']:

        results[column] = {
            'mean': data[column].mean(),
            'median': data[column].median(),
            'minimum': data[column].min(),
            'maximum': data[column].max(),
            'variance': data[column].var(),
            'standard_deviation': data[column].std()
        }

    return results


def calculate_correlation(data):

    correlation = data['temperature'].corr(data['humidity'])

    return correlation
