# services/intervals.py

import numpy as np


# NOTES:
# This file is responsible for measuring forecast uncertainty.
#
# In the app architecture, this belongs in the services layer because
# it performs a core calculation used by the forecasting pipeline.
#
# More specifically:
# - forecasting.py creates model predictions
# - intervals.py measures how wrong those predictions were on past data
# - that error is then used to build confidence bounds for future forecasts
#
# This file is called by forecast_routes.py after historical predictions
# have been created.


def calculate_confidence_band(actual_values: np.ndarray, predicted_values: np.ndarray) -> float:
    """
    NOTES:
    This function calculates the standard deviation of the model's errors.

    Inputs:
    - actual_values: the real historical values from the dataset
    - predicted_values: the model's predicted values for those same historical points

    Output:
    - a single float value representing typical error size

    What this function does:
    1. subtracts predicted values from actual values
    2. this creates "residuals", which are the model's errors
    3. calculates the standard deviation of those residuals

    Formula idea:
    residual = actual - predicted

    Why this matters:
    - if the residuals are small, the model has been close to the real data
    - if the residuals are large, the model has been less accurate
    - we use this value later to create upper and lower forecast bounds

    In simple terms:
    this function answers the question,
    "On average, how spread out are the model's mistakes?"

    Why standard deviation?
    - it gives one number that summarizes how much the errors vary
    - this makes it useful for building a simple confidence interval
    """

    residuals = actual_values - predicted_values

    error_std = np.std(residuals)

    return float(error_std)