"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""
import numpy as np #generating synthetic data 
import matplotlib.pyplot as plt #for creating visualizations 
np.random.seed(42) #for reproducibility 

# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.

def generate_data(seed):
    """
    Generate synthetic temperature sensor data for two sensors.

    This function creates simulated temperature readings from two sensors
    with specified means and standard deviations, along with corresponding
    timestamps. The data is sorted by timestamps to simulate a time series.

    Parameters
    ----------
    seed : int
        Seed for the random number generator to ensure reproducible results.

    Returns
    -------
    timestamps : ndarray of shape (200,)
        Sorted array of timestamps uniformly distributed from 0 to 10 seconds.
    sensor_a : ndarray of shape (200,)
        Temperature readings for Sensor A, normally distributed with mean 25°C
        and standard deviation 3°C, sorted to align with timestamps.
    sensor_b : ndarray of shape (200,)
        Temperature readings for Sensor B, normally distributed with mean 27°C
        and standard deviation 4.5°C, sorted to align with timestamps.
    """
    rng = np.random.default_rng(seed)
    n_readings = 200
    timestamps = rng.uniform(0, 10, size=n_readings)
    sensor_a = rng.normal(loc=25.0, scale=3.0, size=n_readings)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=n_readings)
    
    # Sort timestamps for a time-series ordering, keeping readings aligned.
    order = np.argsort(timestamps)
    timestamps = timestamps[order]
    sensor_a = sensor_a[order]
    sensor_b = sensor_b[order]
    
    return timestamps, sensor_a, sensor_b
