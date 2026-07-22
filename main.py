import streamlit as st

st.set_page_config(
    page_title="Concrete Strength Predictor",
    page_icon="🏗",
    layout="wide"
)


pg = st.navigation([
    st.Page("app.py", title="Concrete Strength Predictor", icon="🏗"),
    st.Page("concrete.py", title="CatBoostRegressor_Model", icon="👨‍⚕️")
])

pg.run()