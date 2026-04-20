# backend/app.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.forecast_routes import router as forecast_router


# NOTES:
# FastAPI is the main framework used to build the backend API.
# This line creates the application object that the server will run.
# Think of this as the main container for the whole backend.
app = FastAPI(
    title="Time Series Forecasting Tool",
    description="A beginner-friendly forecasting backend that loads CSV data, cleans it, forecasts future values, and returns summary insights.",
    version="1.0.0"
)


# NOTES:
# CORS stands for Cross-Origin Resource Sharing.
# Browsers often block communication between a frontend and backend
# if they are running on different ports or origins.
#
# This middleware allows your frontend to send requests to this backend.
# For a school project, allow_origins=["*"] is okay during development.
# Later, in a production app, you would restrict this to specific frontend URLs.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# NOTES:
# This connects the forecast routes to the main app.
# Without this line, FastAPI would not know about the routes defined
# in routes/forecast_routes.py.
#
# Once included, endpoints from forecast_routes.py become live, such as:
# - GET /forecast/
# - POST /forecast/
app.include_router(forecast_router)


@app.get("/")
def home():
    """
    NOTES:
    This is the root or home route of the backend.
    It is useful as a simple test to confirm that the server is running.
    If you visit the base URL in the browser, this message should appear.
    """
    return {
        "message": "Time Series Forecasting API is running."
    }