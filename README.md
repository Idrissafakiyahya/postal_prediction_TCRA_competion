# Postal Prediction TCRA Competition

A Streamlit application that predicts parcel delivery time between major cities in Tanzania using a trained machine-learning regression model.

## Features

- Delivery-time prediction for Dar es Salaam, Arusha, Dodoma, Mwanza, and Mbeya
- Inputs for distance, traffic, weather, delivery type, time of day, and average speed
- Interactive Streamlit user interface
- Saved model and training-column metadata included for immediate use

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```text
   pip install -r requirements.txt
   ```

3. Start the application:

   ```text
   streamlit run app.py
   ```

The application expects `delivery_model.pkl` and `training_columns.pkl` in the project directory.

## Project files

- `app.py` - Streamlit prediction application
- `ml_project.ipynb` - Model development notebook
- `delivery_five_cities_tanzania.csv` - Dataset
- `delivery_model.pkl` - Trained prediction model
- `training_columns.pkl` - Model input-column metadata
- `PROJECT REPORT.docx` - Project report