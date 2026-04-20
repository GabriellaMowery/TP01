# services/forecasting.py

import pandas as pd
import numpy as np


# NOTES:
# This file contains the core forecasting math for the application.
#
# In the app architecture, this belongs in the services layer because
# it performs the main analytical work after the data has been loaded,
# validated, and cleaned.
#
# This file is called by forecast_routes.py once preprocessing is complete.
# Its job is to:
# - find the trend in historical data
# - generate model predictions for historical points
# - generate forecasted values for future dates
#
# The forecasting approach used here is a simple linear trend model.
# That means it fits the best straight line through the historical data.


def fit_linear_trend(df: pd.DataFrame, target_column: str) -> tuple:
    """
    NOTES:
    This function fits a straight trend line to the historical target values.

    Inputs:
    - df: the cleaned pandas DataFrame
    - target_column: the name of the numeric column we want to forecast

    Output:
    - a tuple containing:
      1. slope
      2. intercept

    How it works:
    - it creates a time index like 0, 1, 2, 3, ...
    - it takes the target values from the DataFrame
    - it uses numpy.polyfit to find the best straight line

    The model is:
    y = slope * x + intercept

    Meaning:
    - x is time
    - y is the forecasted target value
    - slope shows whether the line is increasing or decreasing
    - intercept is the starting value of the line

    Why this matters:
    - the slope and intercept define the mathematical model
    - later functions use them to create predictions
    """

    x = np.arange(len(df))
    y = df[target_column].values

    slope, intercept = np.polyfit(x, y, 1)

    return slope, intercept


def make_in_sample_predictions(df: pd.DataFrame, slope: float, intercept: float) -> np.ndarray:
    """
    NOTES:
    This function creates predictions for the historical data points
    that already exist in the dataset.

    Inputs:
    - df: the cleaned pandas DataFrame
    - slope: the slope from the fitted trend line
    - intercept: the intercept from the fitted trend line

    Output:
    - a NumPy array of predicted values for each historical row

    What "in-sample" means:
    - these are predictions for data the model has already seen
    - they are used to compare the model's line to the real values

    Why this matters:
    - we use these predictions to measure error
    - that error helps us estimate forecast uncertainty later
    """

    x = np.arange(len(df))
    predictions = slope * x + intercept

    return predictions


def forecast_future(
    df: pd.DataFrame,
    date_column: str,
    slope: float,
    intercept: float,
    horizon: int,
    error_std: float
) -> list:
    """
    NOTES:
    This function forecasts future values using the fitted trend line.

    Inputs:
    - df: the cleaned pandas DataFrame
    - date_column: the name of the date column
    - slope: the slope from the fitted trend line
    - intercept: the intercept from the fitted trend line
    - horizon: number of future periods to forecast
    - error_std: the standard deviation of past model errors

    Output:
    - a list of dictionaries, where each dictionary represents one future forecast row

    What this function does:
    1. finds the last date in the historical data
    2. creates future dates after that last date
    3. creates future time index values
    4. calculates future predictions using the trend line
    5. builds upper and lower confidence bounds using the error value
    6. returns the results in JSON-friendly format

    Confidence interval formula:
    - lower bound = prediction - 1.96 * error_std
    - upper bound = prediction + 1.96 * error_std

    Why 1.96?
    - it is a common approximation used for a 95% confidence interval
    - for a school project, this is simple and understandable

    Why return a list of dictionaries?
    - route files usually return JSON
    - JSON works well with lists and key-value structures
    """

    last_date = df[date_column].max()

    future_dates = pd.date_range(
        start=last_date + pd.Timedelta(days=1),
        periods=horizon,
        freq="D"
    )

    start_index = len(df)
    future_index = np.arange(start_index, start_index + horizon)

    future_predictions = slope * future_index + intercept

    lower_bound = future_predictions - 1.96 * error_std
    upper_bound = future_predictions + 1.96 * error_std

    forecast_rows = []

    for i in range(horizon):
        forecast_rows.append(
            {
                "date": str(future_dates[i].date()),
                "prediction": round(float(future_predictions[i]), 2),
                "lower_bound": round(float(lower_bound[i]), 2),
                "upper_bound": round(float(upper_bound[i]), 2),
            }
        )

    return forecast_rows