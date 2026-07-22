import streamlit as st
import numpy as np
import pandas as pd
import joblib as jb



cocrete = pd.read_excel(r"C:\Users\HI\Downloads\concrete+compressive+strength\Concrete_Data.xls", engine="xlrd")
cocrete

X = cocrete.drop(["Concrete compressive strength(MPa, megapascals) "], axis=1)
y = cocrete['Concrete compressive strength(MPa, megapascals) ']


from sklearn.model_selection import train_test_split
X_train, X_test, y_train,y_test = train_test_split(X,y, test_size=0.2, random_state=42, shuffle=True)



from catboost import CatBoostRegressor
cat = CatBoostRegressor(random_state=42, verbose=0)


cat.fit(X_train, y_train)  # training model
y_pred = cat.predict(X_test)   #feature_test


from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)
print(mae)
print(mse)
print(rmse)
print(r2)


metrics = {
    "r2": r2,
    "mae": mae,
    "rmse": rmse
}

jb.dump(cat, "models/concrete_model.pkl")
jb.dump(metrics, "models/model_metrics.pkl")



col1,col2,col3 = st.columns(3)

col1.metric("R² Score", f"{metrics['r2']:.3f}")
col2.metric("RMSE", f"{metrics['rmse']:.2f}")
col3.metric("MAE", f"{metrics['mae']:.2f}")


feature_names = [

"Cement (kg/m³)",

"Blast Furnace Slag (kg/m³)",

"Fly Ash (kg/m³)",

"Water (kg/m³)",

"Superplasticizer (kg/m³)",

"Coarse Aggregate (kg/m³)",

"Fine Aggregate (kg/m³)",

"Age (day)"

]


importance = pd.DataFrame({

    "Feature":feature_names,

    "Importance":cat.feature_importances_

}).sort_values(
    "Importance",
    ascending=True
)


import plotly.express as px

fig = px.bar(

    importance,

    x="Importance",

    y="Feature",

    orientation="h",

    text="Importance",

    title="Feature Importance"

)

st.plotly_chart(
    fig,
    use_container_width=True
)







st.sidebar.image("display.jpg", width=120)



st.sidebar.write("""

Model:
CatBoost Regressor

Accuracy:
93.4%

Dataset:
Concrete Compressive Strength Dataset

""")


