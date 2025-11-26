import streamlit as st
from PIL import Image

# buka gambar dari folder asset
img = Image.open("../asset/bunga-lily.jpg")

st.title("Padding")

st.write("Kelompok: 34")
st.markdown("""
- Chika Karena - 0110222015  
- Chery Renata - 0110222011  
- Ira Pratiwi - 0110222162
""")

col1, padding, col2 = st.columns((10,2,10))
with col1:
    col1.image(img)
with col2:
    col2.image(img)