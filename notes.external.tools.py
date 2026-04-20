# ============================================================
# EXTERNAL LIBRARIES — ORIGIN AND PURPOSE
# ============================================================

# OVERVIEW:
# This project uses several external Python libraries. These are not built
# from scratch but are pre-existing, open-source tools created by developers
# and organizations around the world. They are installed using pip and allow
# us to build complex systems efficiently.


# ------------------------------------------------------------
# FASTAPI
# ------------------------------------------------------------

# IMPORT:
# from fastapi import FastAPI, UploadFile, File, Form

# ORIGIN:
# FastAPI was created by Sebastián Ramírez.
# It is an open-source web framework designed for building APIs in Python.

# PURPOSE:
# FastAPI is used to create the backend server and define API endpoints.
# It allows us to:
# - receive HTTP requests (like POST /forecast/)
# - handle file uploads (CSV files)
# - process form inputs (date_column, target_column, horizon)
# - return structured JSON responses

# ROLE IN PROJECT:
# FastAPI is the core framework that connects the frontend (or Swagger UI)
# to the backend logic.


# ------------------------------------------------------------
# UVICORN
# ------------------------------------------------------------

# USED VIA COMMAND:
# python -m uvicorn app:app --reload

# ORIGIN:
# Uvicorn is an ASGI server developed by Encode (same group behind Starlette).

# PURPOSE:
# Uvicorn runs the FastAPI application.
# It:
# - starts a local server
# - listens for incoming requests
# - passes those requests into the FastAPI app
# - sends responses back to the client

# ROLE IN PROJECT:
# Uvicorn is the "engine" that makes the backend run and accessible
# at http://127.0.0.1:8000 (or another port).


# ------------------------------------------------------------
# PANDAS
# ------------------------------------------------------------

# IMPORT:
# import pandas as pd

# ORIGIN:
# Pandas was created by Wes McKinney and is maintained by the open-source community.

# PURPOSE:
# Pandas is used for data handling and manipulation.
# It allows us to:
# - read CSV files into DataFrames (tables)
# - select columns
# - clean and transform data
# - sort and filter rows

# ROLE IN PROJECT:
# Pandas is used in:
# - data_loader.py → reading CSV files
# - preprocessing.py → cleaning and organizing data

# KEY CONCEPT:
# A DataFrame is like a spreadsheet inside Python.


# ------------------------------------------------------------
# NUMPY
# ------------------------------------------------------------

# IMPORT:
# import numpy as np

# ORIGIN:
# NumPy is one of the foundational libraries of scientific computing in Python,
# developed by Travis Oliphant and the open-source community.

# PURPOSE:
# NumPy is used for numerical operations and mathematical calculations.
# It allows us to:
# - create arrays (like x = [0,1,2,...])
# - compute linear regression (np.polyfit)
# - calculate standard deviation (np.std)

# ROLE IN PROJECT:
# NumPy is used in:
# - forecasting.py → fitting the trend line
# - intervals.py → calculating error spread

# KEY CONCEPT:
# NumPy enables fast and efficient mathematical computation.


# ------------------------------------------------------------
# STRINGIO (from io)
# ------------------------------------------------------------

# IMPORT:
# from io import StringIO

# ORIGIN:
# Part of Python’s built-in standard library.

# PURPOSE:
# StringIO allows us to treat a string like a file.

# ROLE IN PROJECT:
# When a CSV file is uploaded, it is read as text.
# StringIO converts that text into a file-like object so pandas can read it:

#     pd.read_csv(StringIO(file_text))

# KEY IDEA:
# It acts as a bridge between raw text and structured data.


# ------------------------------------------------------------
# FASTAPI CORS MIDDLEWARE
# ------------------------------------------------------------

# IMPORT:
# from fastapi.middleware.cors import CORSMiddleware

# ORIGIN:
# Part of FastAPI / Starlette ecosystem.

# PURPOSE:
# CORS (Cross-Origin Resource Sharing) controls how different applications
# communicate across domains or ports.

# ROLE IN PROJECT:
# Allows your frontend (HTML page or future React app) to send requests
# to your backend without being blocked by the browser.

# Example:
# frontend → localhost:3000
# backend  → localhost:8000

# Without CORS, the browser would block this communication.


# ------------------------------------------------------------
# PYTHON STANDARD LIBRARY
# ------------------------------------------------------------

# Examples used:
# - io (StringIO)
# - built-in functions

# ORIGIN:
# Built into Python itself.

# PURPOSE:
# Provides basic tools for file handling, data processing, and system interaction.

# ROLE IN PROJECT:
# Supports data conversion and internal logic without needing extra packages.


# ============================================================
# SUMMARY OF ROLES
# ============================================================

# FastAPI      → builds the API (routes and endpoints)
# Uvicorn      → runs the server
# Pandas       → handles tabular data (CSV → DataFrame)
# NumPy        → performs math and statistics
# StringIO     → converts text into file-like input
# CORSMiddleware → allows frontend-backend communication

# Together, these tools form the backbone of the backend system.


# ============================================================
# KEY TAKEAWAY
# ============================================================

# These libraries allow us to focus on the logic of forecasting
# rather than building everything from scratch.
# They are widely used, well-tested, and standard in real-world
# data science and backend development.