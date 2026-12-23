import streamlit as st
import pandas as pd
from services.api_client import client

st.set_page_config(page_title="Trabalhadores — Gestão de Formação", page_icon="👥")

st.title("👥 Trabalhadores")
st.markdown("Gestão dos funcionários municipais e estrutura hierárquica.")

tab1, tab2 = st.tabs(["📋 Listar", "➕ Novo Trabalhador"])

with tab1:
    st.subheader("Lista de Trabalhadores")
    try:
        trabalhadores = client.listar_trabalhadores()
        departamentos = {d["id"]: d["nome"] for d in client.listar_departamentos()}

        if trabalhadores:
            df = pd.DataFrame(trabalhadores)
            df["departamento"] = df["departamento_id"].map(departamentos)
            df = df[["id", "nome", "email", "cargo", "departamento", "ativo"]]
            df.columns = ["ID", "Nome", "Email", "Cargo", "Departamento", "Ativo"]
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.caption(f"Total: {len(trabalhadores)} trabalhadores")
        else:
            st.info("Ainda não existem trabalhadores registados.")
    except Exception as e:
        st.error(f"Erro ao carregar trabalhadores: {e}")

with tab2:
    st.subheader("Registar Novo Trabalhador")
    try:
        departamentos_list = client.listar_departamentos()
        dep_opcoes = {d["nome"]: d["id"] for d in departamentos_list}
        trabalhadores_list = client.listar_trabalhadores()
        sup_opcoes = {t["nome"]: t["id"] for t in trabalhadores_list}

        with st.form("form_trabalhador"):
            nome = st.text_input("Nome completo *")
            email = st.text_input("Email *")
            cargo = st.text_input("Cargo *")
            num_mec = st.text_input("Número mecanográfico")

            col1, col2 = st.columns(2)
            with col1:
                dep_nome = st.selectbox("Departamento *", options=list(dep_opcoes.keys()))
            with col2:
                sup_nome = st.selectbox(
                    "Superior Hierárquico",
                    options=["— Nenhum —"] + list(sup_opcoes.keys()),
                )

            ativo = st.checkbox("Ativo", value=True)
            submitted = st.form_submit_button("Registar Trabalhador")

            if submitted:
                if nome and email and cargo:
                    dados = {
                        "nome": nome,
                        "email": email,
                        "cargo": cargo,
                        "numero_mecanografico": num_mec or None,
                        "departamento_id": dep_opcoes[dep_nome],
                        "superior_hierarquico_id": (
                            sup_opcoes[sup_nome] if sup_nome != "— Nenhum —" else None
                        ),
                        "ativo": ativo,
                    }
                    try:
                        resultado = client.criar_trabalhador(dados)
                        st.success(f"✅ Trabalhador '{resultado['nome']}' registado com sucesso!")
                    except Exception as e:
                        st.error(f"Erro ao registar: {e}")
                else:
                    st.warning("Preenche os campos obrigatórios (*).")
    except Exception as e:
        st.error(f"Erro ao carregar dados: {e}")
