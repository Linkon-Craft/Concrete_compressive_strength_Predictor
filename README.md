# 🏗 Concrete Compressive Strength Predictor

This project is an end-to-end machine learning application that predicts the compressive strength of concrete based on its mix composition and curing age.

The model was developed using the CatBoost Regressor and deployed as an interactive web application with Streamlit, allowing users to enter concrete mix parameters and receive real-time strength predictions.

## Features

- Predict concrete compressive strength (MPa)
- Interactive Streamlit interface
- Feature importance visualization
- Model performance metrics (R², RMSE, MAE)
- Built with Python, Pandas, Scikit-learn, CatBoost, and Plotly

## Tech Stack

- Python
- Streamlit
- CatBoost
- Pandas
- NumPy
- Scikit-learn
- Plotly

## Model Performance

- **R² Score:** 0.946
- **Cross-Validation R²:** 0.942 ± 0.009
- **RMSE:** 3.80 MPa
- **MAE:** 2.50 MPa