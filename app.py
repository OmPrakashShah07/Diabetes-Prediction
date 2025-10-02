import streamlit as st # pyright: ignore[reportMissingImports]
import pandas as pd
import pickle as pk

st.title('Diabetes')
st.image("https://d3upjtc0wh66ez.cloudfront.net/wp-content/uploads/2024/09/diabetes-symptoms-and-treatment.jpg")


load_model = pk.load(open('diabetes.pickle','rb'))


# ---------------user input -------------------
Pregnancies = st.number_input("Enter your pregnancies count = ")
Glucose = st.number_input("Enter your Glucose number = ")
BP = st.number_input("Enter your Blood pressure = ")
Skin_Thickness = st.number_input("Enter your skin thickness = ")
Insulin = st.number_input("Enter your insulin = ")
Height = st.number_input("Enter your height in Feet = ", min_value=0.0, format="%.2f")
Weight = st.number_input("Enter your weight in KG = ", min_value=0.0, format="%.2f")
Diabetes_Pedigree_Function = st.number_input("Enter your Diabetes pedigree Function = ")
Age = st.number_input("Enter your age = ")

HeightMeter = Height * 0.3048

if HeightMeter > 0:
    BMI = Weight / (HeightMeter ** 2)
else:
    BMI = 0


# Index(['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin',
#        'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'],
if st.button("Predict"):
    df = pd.DataFrame({
        'Pregnancies':[Pregnancies],
        'Glucose':[Glucose],
        'BloodPressure':[BP],
        'SkinThickness':[Skin_Thickness],
        'Insulin':[Insulin],
        'BMI':[BMI],
        'DiabetesPedigreeFunction':[Diabetes_Pedigree_Function],
        'Age':[Age]
    })
    st.dataframe(df)
    result = load_model.predict(df)
    if result == 1:
        st.success("Oops! you are diabetes person")
    else:
        st.error("Great! you are healthly person")