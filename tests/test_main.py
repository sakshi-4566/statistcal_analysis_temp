import sys
import os

sys.path.insert(
    0,
    os.path.join(os.path.dirname(__file__), '..', 'src')
)

import pandas as pd

from modules.statistical_analysis import (
    calculate_statistics,
    calculate_correlation
)


def test_calculate_statistics():

    data = pd.DataFrame({
        'temperature': [20, 30, 40],
        'humidity': [60, 70, 80]
    })

    result = calculate_statistics(data)

    assert result['temperature']['mean'] == 30
    assert result['humidity']['mean'] == 70


def test_calculate_correlation():

    data = pd.DataFrame({
        'temperature': [20, 30, 40],
        'humidity': [60, 70, 80]
    })

    result = calculate_correlation(data)

    assert round(result, 2) == 1.00
