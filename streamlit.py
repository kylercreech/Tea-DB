import streamlit as st
from db import get_options

st.title("TeaDB")
st.header("Welcome to TeaDB")
st.subheader("Log steeps, view your steep data, and more!")

teas = get_options("Teas", "tea_id", "tea_name", "vintage")
st.table(teas)