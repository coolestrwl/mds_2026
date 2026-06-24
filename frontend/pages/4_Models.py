import sqlite3
import pandas as pd
import streamlit as st

st.title("Models comparison")

def load_data():
    conn = sqlite3.connect("models.db")
    df = pd.read_sql_query("SELECT * FROM training_results ORDER BY model_type, id DESC", conn)
    conn.close()
    return df

st.button("Обновить")

try:
    df = load_data()
except Exception as e:
    st.error(str(e))

st.subheader("Logistic Regression")
st.dataframe(df[df['model_type'] == 'logistic_regression'])

st.divider()

st.subheader("KNN")
st.dataframe(df[df['model_type'] == 'knn'])
