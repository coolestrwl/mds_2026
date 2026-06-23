import streamlit as st
import numpy as np
import pandas as pd


st.set_page_config(page_title="Это косинус", layout="wide")

if "delta" not in st.session_state:
    st.session_state.delta = 3


st.header("График: косинус")

st.session_state = st.slider("Delta", 1, 10, 2)

x = np.linspace(0, 10, 100)
y = np.cos(x) + st.session_state

df = pd.DataFrame({
    'x': x,
    'cos(x)': y
})

st.line_chart(df.set_index('x')['cos(x)'])

expander = st.expander("DEBUG", expanded=True)
expander.text(st.session_state)