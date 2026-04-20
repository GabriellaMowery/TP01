# Backend Project Structure
#
# backend/
#   app.py
#     -> Initializes and runs the FastAPI application.
#     -> Connects middleware (like CORS) and includes all route files.
#     -> Acts as the main entry point when starting the server.
#
#   routes/
#     -> Contains all API endpoints that users interact with.
#
#     forecast_routes.py
#       -> Defines endpoints for uploading data and generating forecasts.
#       -> Receives user input (file, columns, horizon) and calls service functions.
#
#     agent_routes.py
#       -> Defines endpoints for AI interaction (chat or explanations).
#       -> Connects user questions to agent tools and returns responses.
#
#   services/
#     -> Contains the core logic and computations of the application.
#
#     data_loader.py
#       -> Reads CSV or file input and converts it into a pandas DataFrame.
#
#     validator.py
#       -> Checks that required columns exist and data types are correct.
#       -> Raises errors if input data is invalid.
#
#     preprocessing.py
#       -> Cleans and prepares data (handles missing values, sorts by date, formats columns).
#
#     forecasting.py
#       -> Implements forecasting algorithms (e.g., linear trend, moving average).
#       -> Generates predicted future values based on historical data.
#
#     intervals.py
#       -> Calculates uncertainty ranges (confidence intervals) around predictions.
#
#     commentary.py
#       -> Converts numerical results into human-readable summaries (e.g., trend direction).
#
#     agent_tools.py
#       -> Wraps core functions into tools that an AI agent can call safely.
#       -> Ensures the agent uses predefined logic instead of generating its own calculations.
#
#   models/
#     -> Defines structured data formats used in requests and responses.
#
#     schemas.py
#       -> Specifies expected input/output formats using validation models.
#       -> Ensures consistent and correct data exchange between frontend and backend.
#
#   utils/
#     -> Provides reusable helper functions used across multiple parts of the app.
#
#     date_utils.py
#       -> Handles date parsing, formatting, and time-based calculations.
#
#     plotting.py
#       -> Generates visualizations such as line charts and forecast plots.
#
# NOTES:
# - routes handle incoming requests
# - services perform the main computations
# - models enforce structure and validation
# - utils provide shared helper functionality




#