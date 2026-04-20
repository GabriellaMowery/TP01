# routes/forecast_routes.py

from fastapi import APIRouter, UploadFile, File, Form

from services.data_loader import load_csv_to_dataframe
from services.validator import (
    validate_columns,
    validate_dataframe_not_empty,
    validate_minimum_rows,
    validate_required_inputs,
)
from services.preprocessing import clean_data
from services.forecasting import (
    fit_linear_trend,
    make_in_sample_predictions,
    forecast_future,
)
from services.intervals import calculate_confidence_band
from services.commentary import describe_trend


# NOTES:
# APIRouter groups related routes together.
# This file contains the forecasting endpoints for the app.
#
# In the app architecture:
# - app.py connects this router to the main FastAPI app
# - this route file receives requests from the frontend
# - this route file then calls service-layer functions in the correct order
#
# So this file is not the place where the math or data cleaning lives.
# Instead, it acts like the traffic controller that sends work to the right service file.
router = APIRouter(prefix="/forecast", tags=["Forecast"])


@router.get("/")
def forecast_home():
    """
    NOTES:
    This is a simple test route.
    It helps confirm that the forecast routes are connected correctly.
    """
    return {
        "message": "Forecast routes are running."
    }


@router.post("/")
async def forecast_endpoint(
    file: UploadFile = File(...),
    date_column: str = Form(...),
    target_column: str = Form(...),
    horizon: int = Form(...)
):
    """
    NOTES:
    This is the main forecast route.

    It receives:
    - an uploaded CSV file
    - the name of the date column
    - the name of the target column
    - the forecast horizon (how many future periods to predict)

    This route coordinates the full forecasting pipeline by calling
    the service files in the correct order:

    1. validator.py
       -> checks the user inputs first

    2. data_loader.py
       -> loads the uploaded CSV into a DataFrame

    3. validator.py
       -> checks that the DataFrame is usable and has the required columns

    4. preprocessing.py
       -> cleans the DataFrame and prepares it for forecasting

    5. validator.py
       -> checks that enough clean rows remain after preprocessing

    6. forecasting.py
       -> fits the trend model and creates predictions

    7. intervals.py
       -> calculates uncertainty based on historical errors

    8. forecasting.py
       -> generates future forecast values and confidence bounds

    9. commentary.py
       -> turns the slope into a plain-English trend description

    10. route response
        -> returns everything in JSON format for the frontend
    """
    try:
        # NOTES:
        # Step 1: Validate the raw user inputs before doing any data work.
        validate_required_inputs(date_column, target_column, horizon)

        # NOTES:
        # Step 2: Read the uploaded file as bytes, then decode it into text.
        # CSV uploads arrive as raw file content, so we convert it into a string.
        contents = await file.read()
        file_text = contents.decode("utf-8")

        # NOTES:
        # Step 3: Load the CSV text into a pandas DataFrame.
        # This work is handled by data_loader.py.
        df = load_csv_to_dataframe(file_text)

        # NOTES:
        # Step 4: Validate the raw DataFrame before cleaning it.
        # We check that:
        # - the file is not empty
        # - the selected columns actually exist
        validate_dataframe_not_empty(df)
        validate_columns(df, date_column, target_column)

        # NOTES:
        # Step 5: Clean and prepare the data using preprocessing.py.
        # This converts dates, converts numbers, removes bad rows,
        # sorts the data by date, and resets row numbering.
        cleaned_df = clean_data(df, date_column, target_column)

        # NOTES:
        # Step 6: Validate the cleaned DataFrame.
        # This is important because cleaning may remove unusable rows.
        validate_minimum_rows(cleaned_df, minimum_rows=2)

        # NOTES:
        # Step 7: Fit the linear trend model.
        # This gives us the slope and intercept for the best-fit line.
        slope, intercept = fit_linear_trend(cleaned_df, target_column)

        # NOTES:
        # Step 8: Generate predictions for the historical data.
        # These are used to compare model predictions to real past values.
        historical_predictions = make_in_sample_predictions(
            cleaned_df,
            slope,
            intercept
        )

        # NOTES:
        # Step 9: Measure historical error using intervals.py.
        # This gives us a standard deviation value that represents uncertainty.
        error_std = calculate_confidence_band(
            actual_values=cleaned_df[target_column].values,
            predicted_values=historical_predictions
        )

        # NOTES:
        # Step 10: Generate future forecast values using forecasting.py.
        # This also creates upper and lower confidence bounds.
        forecast_data = forecast_future(
            df=cleaned_df,
            date_column=date_column,
            slope=slope,
            intercept=intercept,
            horizon=horizon,
            error_std=error_std
        )

        # NOTES:
        # Step 11: Turn the numerical slope into a readable trend label.
        # This work is handled by commentary.py.
        trend_label = describe_trend(slope)

        # NOTES:
        # Step 12: Convert cleaned historical data into a JSON-friendly format.
        history_data = []
        for _, row in cleaned_df.iterrows():
            history_data.append(
                {
                    "date": str(row[date_column].date()),
                    "value": round(float(row[target_column]), 2)
                }
            )

        # NOTES:
        # Step 13: Return the final structured response.
        # This response can be used by the frontend to display:
        # - historical chart data
        # - forecast chart data
        # - summary insights
        return {
            "history": history_data,
            "forecast": forecast_data,
            "summary": {
                "trend": trend_label,
                "slope": round(float(slope), 4),
                "intercept": round(float(intercept), 4),
                "uncertainty_std": round(float(error_std), 4),
                "rows_used": len(cleaned_df)
            }
        }

    except Exception as e:
        # NOTES:
        # If any step fails, return the error in JSON format.
        # This makes debugging easier while building the project.
        return {
            "error": str(e)
        }