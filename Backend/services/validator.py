# services/validator.py

import pandas as pd


# NOTES:
# This file is responsible for checking whether the uploaded data
# is valid enough to continue through the app.
#
# "Validation" means checking that the data has what we expect before
# we try to clean it, analyze it, or forecast it.
#
# This is important because if required columns are missing or empty,
# later parts of the program may break.


def validate_columns(df: pd.DataFrame, date_column: str, target_column: str) -> None:
    """
    NOTES:
    This function checks whether the selected date column and target column
    actually exist inside the uploaded DataFrame.

    Inputs:
    - df: the pandas DataFrame created from the uploaded CSV
    - date_column: the name of the column that should contain dates
    - target_column: the name of the column that should contain the values to forecast

    Output:
    - None

    Why return None?
    - This function is only checking for problems.
    - If everything is okay, it does nothing and allows the program to continue.
    - If something is wrong, it raises an error.

    What this protects against:
    - spelling mistakes in column names
    - users choosing columns that are not in the uploaded file
    """

    if date_column not in df.columns:
        raise ValueError(
            f"Date column '{date_column}' was not found in the uploaded dataset."
        )

    if target_column not in df.columns:
        raise ValueError(
            f"Target column '{target_column}' was not found in the uploaded dataset."
        )


def validate_dataframe_not_empty(df: pd.DataFrame) -> None:
    """
    NOTES:
    This function checks whether the DataFrame contains any rows.

    Why this matters:
    - A completely empty dataset cannot be cleaned or forecasted.
    - It is better to catch that early and show a clear message.

    If the DataFrame has no rows, the function raises an error.
    """

    if df.empty:
        raise ValueError("The uploaded dataset is empty.")


def validate_minimum_rows(df: pd.DataFrame, minimum_rows: int = 2) -> None:
    """
    NOTES:
    This function checks whether the DataFrame has at least a minimum
    number of rows.

    Inputs:
    - df: the pandas DataFrame
    - minimum_rows: the minimum number of rows required

    Why this matters:
    - Forecasting needs enough historical data to detect a pattern.
    - For a simple trend line, we need at least 2 usable rows.
    - Later, if you upgrade the model, you might increase this number.

    Example:
    - 1 row = not enough to find a trend
    - 2 or more rows = enough to begin simple forecasting
    """

    if len(df) < minimum_rows:
        raise ValueError(
            f"The dataset must contain at least {minimum_rows} rows."
        )


def validate_required_inputs(date_column: str, target_column: str, horizon: int) -> None:
    """
    NOTES:
    This function checks whether the user-provided inputs are sensible.

    Inputs:
    - date_column: selected date column name
    - target_column: selected target column name
    - horizon: number of future time steps to forecast

    What it checks:
    - date column name is not blank
    - target column name is not blank
    - horizon is greater than zero

    Why this matters:
    - Even before checking the DataFrame itself, we want to make sure
      the user's input values make sense.
    """

    if not date_column or not date_column.strip():
        raise ValueError("A date column name is required.")

    if not target_column or not target_column.strip():
        raise ValueError("A target column name is required.")

    if horizon <= 0:
        raise ValueError("Forecast horizon must be greater than 0.")