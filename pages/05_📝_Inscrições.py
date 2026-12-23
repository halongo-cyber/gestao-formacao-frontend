import streamlit as st
import pandas as pd
from services.api_client import client

st.set_page_config(page_title="Inscrições — Gestão de Formação", page_icon="📝")

st.title("📝 Inscrições")
st.markdown("Gestão de inscrições de formandos nas turmas.")

tab1, tab2 = st.tabs(["📋 Listar Inscrições", "➕ Nova Inscrição"])

with tab1:
    st.subheader("Inscrições Existentes")
    try:
        inscricoes = client.listar_inscricoes()
        if inscricoes:
            trabalhadores = {t["id"]: t["nome"] for t in client.listar_trabalhadores()}
            turmas = {t["id"]: t["codigo"] for t in client.listar_turmas()}

            df = pd.DataFrame(inscricoes)
            df["trabalhador"] = df["trabalhador_id"].map(trabalhadores)
            df["turma"] = df["turma_id"].map(turmas)
            cols = ["id", "trabalhador", "turma", "data_inscricao", "estado"]
            df = df[[c for c in cols if c in df.columns]]
            df.columns = ["ID", "Formando", "Turma", "Data Inscrição", "Estado"][:len(df.columns)]
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.caption(f"Total: {len(inscricoes)} inscrições")
        else:
            st.info("Ainda não existem inscrições.")
    except Exception as e:
        st.error(f"Erro ao carregar: {e}")

with tab2:
    st.subheader("Nova Inscrição")
    try:
        trabalhadores = client.listar_trabalhadores()
        turmas = client.listar_turmas()

        if not trabalhadores:
            st.warning("Regista primeiro trabalhadores.")
        elif not turmas:
            st.warning("Cria primeiro turmas.")
        else:
            trab_opcoes = {t["nome"]: t["id"] for t in trabalhadores}
            turma_opcoes = {t["codigo"]: t["id"] for t in turmas}

            with st.form("form_inscricao"):
                trab_sel = st.selectbox("Trabalhador *", options=list(trab_opcoes.keys()))
                turma_sel = st.selectbox("Turma *", options=list(turma_opcoes.keys()))
                submitted = st.form_submit_button("Inscrever")

                if submitted:
                    dados = {
                        "trabalhador_id": trab_opcoes[trab_sel],
                        "turma_id": turma_opcoes[turma_sel],
                    }
                    try:
                        resultado = client.criar_inscricao(dados)
                        st.success(f"✅ Inscrição criada com sucesso (ID: {resultado['id']})!")
                    except Exception as e:
                        st.error(f"Erro ao inscrever: {e}")
    except Exception as e:
        st.error(f"Erro: {e}")
