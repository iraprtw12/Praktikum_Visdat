import streamlit as st 

st.title("Columns")
st.write("Kelompok: 34")
st.markdown("""  
- Chika Karena - 0110222015  
- Chery Renata - 0110222011  
- Ira Pratiwi - 01102222162""")

col1, col2, = st.columns(2)

col1.write("Ini adalah kolom pertama")
col1.image("../../Praktikum01/asset/bunga-lily.jpg")
col2.write("Ini adalah kolom kedua")
col2.image("../../Praktikum01/asset/bunga-lily.jpg")