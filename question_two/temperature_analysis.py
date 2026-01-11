import os
import pandas as pd
import numpy as np
from pathlib import Path

# Configuration Constants
TEMPERATURES_FOLDER = "temperatures"
OUTPUT_SEASONAL_AVG = "average_temp.txt"
OUTPUT_TEMP_RANGE = "largest_temp_range_station.txt"
OUTPUT_TEMP_STABILITY = "temperature_stability_stations.txt"

# Australian Seasons Definition
SEASONS = {
    'Summer': [12, 1, 2],
    'Autumn': [3, 4, 5],
    'Winter': [6, 7, 8],
    'Spring': [9, 10, 11]
}

if __name__ == "__main__":
    print("Temperature Data Analysis Program - v0.1")
    print("Setting up project structure...")