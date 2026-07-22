import streamlit as st
import joblib as jb
import pandas as pd

model = jb.load("models/concrete_model.pkl")
metrics = jb.load("models/model_metrics.pkl")

if "prediction" not in st.session_state:
    st.session_state.prediction = None

    

st.set_page_config(
    page_title="Concrete Strength Predictor",
    page_icon="🏗",
    layout="wide"
)



st.title("🏗 Concrete Compressive Strength Prediction")


st.markdown("""
Predict the compressive strength of concrete using a
**CatBoost Machine Learning Model**.
""")

st.sidebar.info("""
Enter the concrete mix proportions and curing age,
then click **Predict** to estimate the compressive
strength using a trained CatBoost model.
""")


col1, col2 = st.columns(2)

with col1:

    cement = st.number_input(
        "Cement",
        min_value=0.0,
        value=540.0
    )

    slag = st.number_input(
        "Blast Furnace Slag",
        value=0.0
    )

    flyash = st.number_input(
        "Fly Ash",
        value=0.0
    )

    water = st.number_input(
        "Water",
        value=162.0
    )

with col2:

    superplasticizer = st.number_input(
        "Superplasticizer",
        value=2.5
    )

    coarse = st.number_input(
        "Coarse Aggregate",
        value=1040.0
    )

    fine = st.number_input(
        "Fine Aggregate",
        value=676.0
    )

    age = st.number_input(
        "Age (Days)",
        value=28
    )



if st.button("Predict"):

    sample = pd.DataFrame({

        "Cement (component 1)(kg in a m^3 mixture)":[cement],

        "Blast Furnace Slag (component 2)(kg in a m^3 mixture)":[slag],

        "Fly Ash (component 3)(kg in a m^3 mixture)":[flyash],

        "Water  (component 4)(kg in a m^3 mixture)":[water],

        "Superplasticizer (component 5)(kg in a m^3 mixture)":[superplasticizer],

        "Coarse Aggregate  (component 6)(kg in a m^3 mixture)":[coarse],

        "Fine Aggregate (component 7)(kg in a m^3 mixture)":[fine],

        "Age (day)":[age]

    })

    prediction = model.predict(sample)[0]
    st.session_state.prediction = model.predict(sample)[0]

    st.success(f"Predicted Strength = {prediction:.2f} MPa")




    if prediction < 20:

        st.error("Low Strength Concrete")

    elif prediction < 40:

        st.warning("Normal Strength Concrete")

    else:

        st.success("High Strength Concrete")



if st.session_state.prediction is not None:

    st.markdown(f"""
        <div style='
        background:#0E1117;
        padding:25px;
        border-radius:15px;
        text-align:center;
        box-shadow:0px 0px 15px gray;'> 
        <h2 style='color:white;'>
        Predicted Concrete Strength
        </h2></div>

        <h1 style='color:#00FFAA;'>

        {st.session_state.prediction:.2f} MPa

        </h1>
        
        """, unsafe_allow_html=True)

