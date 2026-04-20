# ============================================================
# BACKEND FUNCTIONALITY TESTING NOTES (END-TO-END)
# ============================================================

# OVERVIEW:
# These steps verify that the backend is not only running,
# but also functioning correctly across the full forecasting pipeline.


# ------------------------------------------------------------
# 1. NAVIGATE TO BACKEND FOLDER
# ------------------------------------------------------------

# Commands:
# cd C:\TP01\backend
# pwd

# Purpose:
# - Ensure commands are executed from the correct directory
# - Required for Python imports and server startup


# ------------------------------------------------------------
# 2. START THE BACKEND SERVER
# ------------------------------------------------------------

# Command:
# python -m uvicorn app:app --reload --port 8015

# Purpose:
# - Starts FastAPI server
# - Enables communication between:
#   - terminal (server)
#   - browser/API client
#   - routes
#   - services

# Expected Output:
# INFO: Uvicorn running on http://127.0.0.1:8015
# INFO: Application startup complete

# NOTE:
# Leave this terminal running


# ------------------------------------------------------------
# 3. VERIFY HOME ENDPOINT
# ------------------------------------------------------------

# Command (new terminal):
# Invoke-WebRequest http://127.0.0.1:8015/

# Purpose:
# - Confirms server is live and responding

# Expected:
# {"message":"Time Series Forecasting API is running."}


# ------------------------------------------------------------
# 4. CREATE TEST CSV (VALID DATA)
# ------------------------------------------------------------

# Command:
# @"
# date,sales
# 2024-01-01,100
# 2024-01-02,110
# 2024-01-03,105
# 2024-01-04,120
# 2024-01-05,130
# "@ | Set-Content test.csv

# Purpose:
# - Creates simple upward-trend dataset
# - Used to verify forecasting logic


# ------------------------------------------------------------
# 5. VERIFY FILE CONTENT
# ------------------------------------------------------------

# Command:
# Get-Content .\test.csv

# Purpose:
# - Ensures file was created correctly


# ------------------------------------------------------------
# 6. TEST FORECAST ENDPOINT
# ------------------------------------------------------------

# Command:
# curl.exe -X POST "http://127.0.0.1:8015/forecast/" `
#   -F "file=@test.csv" `
#   -F "date_column=date" `
#   -F "target_column=sales" `
#   -F "horizon=5"

# Purpose:
# - Runs full forecasting pipeline

# Flow:
# terminal request
#   → app.py
#   → forecast_routes.py
#   → data_loader.py
#   → validator.py
#   → preprocessing.py
#   → forecasting.py
#   → intervals.py
#   → commentary.py
#   → JSON response


# ------------------------------------------------------------
# 7. EXPECTED OUTPUT STRUCTURE
# ------------------------------------------------------------

# {
#   "history": [...],
#   "forecast": [...],
#   "summary": {
#     "trend": "upward",
#     "slope": ...,
#     "intercept": ...,
#     "uncertainty_std": ...,
#     "rows_used": 5
#   }
# }

# Checks:
# - history exists
# - forecast exists
# - trend is "upward"
# - rows_used = 5


# ------------------------------------------------------------
# 8. TEST INVALID INPUT (COLUMN ERROR)
# ------------------------------------------------------------

# Command:
# curl.exe -X POST "http://127.0.0.1:8015/forecast/" `
#   -F "file=@test.csv" `
#   -F "date_column=wrong_date" `
#   -F "target_column=sales" `
#   -F "horizon=5"

# Purpose:
# - Verifies validator.py catches incorrect column names

# Expected:
# error message about missing column


# ------------------------------------------------------------
# 9. TEST INVALID INPUT (HORIZON ERROR)
# ------------------------------------------------------------

# Command:
# curl.exe -X POST "http://127.0.0.1:8015/forecast/" `
#   -F "file=@test.csv" `
#   -F "date_column=date" `
#   -F "target_column=sales" `
#   -F "horizon=0"

# Purpose:
# - Verifies validation rules for forecast length


# ------------------------------------------------------------
# 10. TEST DATA CLEANING (MESSY DATA)
# ------------------------------------------------------------

# Create messy file:
# @"
# date,sales,region
# 2024-01-01,100,East
# 2024-01-02,110,West
# bad-date,115,East
# 2024-01-04,,North
# 2024-01-05,130,South
# "@ | Set-Content messy_test.csv

# Run:
# curl.exe -X POST "http://127.0.0.1:8015/forecast/" `
#   -F "file=@messy_test.csv" `
#   -F "date_column=date" `
#   -F "target_column=sales" `
#   -F "horizon=3"

# Purpose:
# - Verifies preprocessing.py behavior:
#   - removes invalid dates
#   - removes missing values
#   - ignores extra columns
#   - keeps usable rows


# ------------------------------------------------------------
# 11. WHAT EACH TEST VALIDATES
# ------------------------------------------------------------

# Home route:
# - server running
# - routing works

# Valid forecast:
# - file upload works
# - inputs processed correctly
# - full pipeline executes

# Wrong column:
# - validation layer works

# Invalid horizon:
# - input rules enforced

# Messy data:
# - preprocessing correctly cleans dataset


# ------------------------------------------------------------
# 12. FINAL COMPACT TEST SEQUENCE
# ------------------------------------------------------------

# Invoke-WebRequest http://127.0.0.1:8015/

# @"
# date,sales
# 2024-01-01,100
# 2024-01-02,110
# 2024-01-03,105
# 2024-01-04,120
# 2024-01-05,130
# "@ | Set-Content test.csv

# curl.exe -X POST "http://127.0.0.1:8015/forecast/" `
#   -F "file=@test.csv" `
#   -F "date_column=date" `
#   -F "target_column=sales" `
#   -F "horizon=5"

# curl.exe -X POST "http://127.0.0.1:8015/forecast/" `
#   -F "file=@test.csv" `
#   -F "date_column=wrong_date" `
#   -F "target_column=sales" `
#   -F "horizon=5"


# ------------------------------------------------------------
# SOURCE NOTE
# ------------------------------------------------------------

# These steps were derived from your functionality testing document:
# :contentReference[oaicite:0]{index=0}

# They represent a complete end-to-end validation of backend functionality.