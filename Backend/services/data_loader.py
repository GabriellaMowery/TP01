# services/data_loader.py

import pandas as pd
from io import StringIO


# NOTES:
# This file is responsible for loading CSV data into pandas.
# A pandas DataFrame is like a spreadsheet or table inside Python.
# We keep this logic in its own file so the app stays organized.


def load_csv_to_dataframe(file_text: str) -> pd.DataFrame:
    """
    NOTES:
    This function takes the raw text from an uploaded CSV file
    and converts it into a pandas DataFrame.

    Input:
    - file_text: the CSV content as a normal text string

    Output:
    - a pandas DataFrame

    Why we use StringIO:
    - pandas.read_csv normally expects a file
    - uploaded CSV content is often read in as plain text
    - StringIO wraps that text so pandas can treat it like a file

    Example:
    CSV text:
        date,sales
        2024-01-01,100
        2024-01-02,110

    Becomes a DataFrame with columns:
        date | sales
    """
    dataframe = pd.read_csv(StringIO(file_text))
    return dataframe