import streamlit as st
import datetime
st.title("Sistema de Gestão de Clientes")
with st.form("cadastro_cliente", clear_on_submit=True):
  client_name=st.text_input("Digite o nome do cliente")
  client_address=st.text_input("Digite o endereço")
  birth_date=st.date_input("Escolha a data de nascimento",value=datetime.date(2000, 1, 1), min_value=datetime.date(1900, 1, 1), max_value=datetime.date.today())
  client_type=st.selectbox("Tipo de cliente",["Pessoa física", "Pessoa Jurídica"])
  save_button=st.form_submit_button("Cadastrar cliente")
if save_button:
    if client_name !=" " and client_address !=" " and " " in client_name:
        with open("clientes.csv", "a",encoding="utf8") as arquivo:
         arquivo.write(f"{client_name},{client_address},{birth_date},{client_type}\n")
        st.success(f"Cadastro de {client_name} realizado com sucesso!")
    else:
     if " " not in client_name and client_name != " ":
        st.error("Por favor,digite o nome completo(Nome e Sobrenome).")
        st.error("Campos obrigatórios ausentes.Verifique Nome e Endereço")