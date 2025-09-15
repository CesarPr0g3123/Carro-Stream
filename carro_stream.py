import streamlit as st
from PIL import Image

st.title('Tabela de Carros')

nome = st.text_input("Digite o nome do carro: ")
modelo = st.text_input("Digite o modelo do carro: ")
valor = st.text_input("Digite o valor do carro: ")
consumo = st.text_input("Digite o consumo Km/L: ")

carregar_imagem = st.file_uploader("Imagem do carro(JPEG)", type=["jpg","jpeg"])


st.write(f"Nome do carro: {nome}")
st.write(f"Modelo do carro: {modelo}")
st.write(f"Valor do carro: R${valor},00")
st.write(f"Consumo do carro: Km/L {consumo}")

if carregar_imagem is not None:
    image = Image.open(carregar_imagem)
    st.image(image, caption="Imagem carregada", use_column_width=True)