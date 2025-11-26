import streamlit as st
from PIL import Image

# buka gambar dari folder asset
img = Image.open("../asset/bunga-lily.jpg")

st.title("Space-Out Columns")
st.write("Kelompok: 34")
st.markdown("""
- Chika Karena - 0110222015  
- Chery Renata - 0110222011  
- Ira Pratiwi - 0110222162
""")

for a in range(2):
    cols = st.columns((3, 1, 2, 1))
    cols[0].image(img)
    cols[1].image(img)
    cols[2].image(img)
    cols[3].image(img)

