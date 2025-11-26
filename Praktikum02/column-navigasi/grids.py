import streamlit as st
from PIL import Image

# buka gambar dari folder asset
img = Image.open("../asset/bunga-lily.jpg")

st.title("Grid")

st.write("Kelompok: 34")
st.markdown("""
- Chika Karena - 0110222015  
- Chery Renata - 0110222011  
- Ira Pratiwi - 0110222162
""")

# tampilkan gambar dalam 4 kolom
for a in range(4):
    cols = st.columns((1, 1, 1, 1))
    cols[0].image(img)
    cols[1].image(img)
    cols[2].image(img)
    cols[3].image(img)
