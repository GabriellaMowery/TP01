# services/preprocessing.py

import pandas as pd


# NOTES:
# This file is responsible for preparing raw uploaded data so it is ready
# for forecasting.
#
# "Preprocessing" means cleaning and organizing the data before any math happens.
# This belongs in the services layer because it performs one of the core backend jobs.
#
# In the app flow, this file is called by forecast_routes.py after the raw data
# has been loaded and basic checks have been completed.


def clean_data(df: pd.DataFrame, date_column: str, target_column: str) -> pd.DataFrame:
    """
    NOTES:
    This function takes the raw DataFrame and returns a cleaned version
    that is ready for forecasting.

    Inputs:
    - df: the original pandas DataFrame created from the uploaded CSV
    - date_column: the name of the column containing dates
    - target_column: the name of the column containing the values to forecast

    Output:
    - a cleaned pandas DataFrame with only the needed columns

    What this function does step by step:
    1. keeps only the date column and target column
    2. makes a copy so the original DataFrame is not accidentally changed
    3. converts the date column into real datetime values
    4. converts the target column into numeric values
    5. removes rows where either value could not be converted
    6. sorts the rows by date from oldest to newest
    7. resets the row numbers for a clean final table

    Why this matters:
    - forecasting depends on clean numeric values
    - dates must be in true date format
    - rows must be in time order
    - bad or missing rows can break later calculations
    """

    cleaned_df = df[[date_column, target_column]].copy()

    cleaned_df[date_column] = pd.to_datetime(
        cleaned_df[date_column],
        errors="coerce"
    )

    cleaned_df[target_column] = pd.to_numeric(
        cleaned_df[target_column],
        errors="coerce"
    )

    cleaned_df = cleaned_df.dropna(subset=[date_column, target_column])

    cleaned_df = cleaned_df.sort_values(by=date_column)

    cleaned_df = cleaned_df.reset_index(drop=True)

    return cleaned_df