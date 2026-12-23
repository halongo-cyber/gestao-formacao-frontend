import streamlit as st
import pandas as pd
from services.api_client import client

st.set_page_config(page_title="Ações de Formação — Gestão de Formação", page_icon="📚")

st.title("📚 Ações de Formação")
st.markdown("Cursos e ações de formação definidos com base nas necessidades diagnosticadas.")

tab1, tab2 = st.tabs(["📋 Listar Ações", "➕ Nova Ação"])

with tab1:
    st.subheader("Ações de Formação Existentes")
    try:
        acoes = client.listar_acoes()
        if acoes:
            df = pd.DataFrame(acoes)
            cols = ["id", "codigo", "titulo", "modalidade", "duracao_horas", "estado"]
            df = df[[c for c in cols if c in df.columns]]
            df.columns = ["ID", "Código", "Título", "Modalidade", "Duração (h)", "Estado"][:len(df.columns)]
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.caption(f"Total: {len(acoes)} ações")
        else:
            st.info("Ainda não existem ações de formação criadas.")
    except Exception as e:
        st.error(f"Erro ao carregar: {e}")

with tab2:
    st.subheader("Criar Nova Ação de Formação")
    try:
        necessidades = client.listar_necessidades()
        departamentos = client.listar_departamentos()

        with st.form("form_acao"):
            col1, col2 = st.columns(2)
            with col1:
                codigo = st.text_input("Código *", placeholder="EX: AF-2025-001")
                titulo = st.text_input("Título *")
                modalidade = st.selectbox("Modalidade", ["Presencial", "E-learning", "B-learning"])
                duracao = st.number_input("Duração (horas)", min_value=0.0, value=7.0, step=0.5)
            with col2:
                estado = st.selectbox("Estado", ["planeada", "em_curso", "concluida", "cancelada"])
                dep_opcoes = {d["nome"]: d["id"] for d in departamentos}
                dep_sel = st.selectbox("Departamento", options=["— Todos —"] + list(dep_opcoes.keys()))

            descricao = st.text_area("Descrição")
            objetivos = st.text_area("Objetivos")
            conteudos = st.text_area("Conteúdos programáticos")

            st.markdown("##### Necessidades que esta ação responde:")
            if necessidades:
                nec_opcoes = {f"{n['area']}: {n['descricao'][:40]}...": n["id"] for n in necessidades}
                nec_sel = st.multiselect("Seleciona as necessidades", options=list(nec_opcoes.keys()))
            else:
                st.caption("Sem necessidades registadas.")
                nec_sel = []

            submitted = st.form_submit_button("Criar Ação de Formação")

            if submitted:
                if codigo and titulo:
                    dados = {
                        "codigo": codigo,
                        "titulo": titulo,
                        "descricao": descricao or None,
                        "objetivos": objetivos or None,
                        "conteudos": conteudos or None,
                        "duracao_horas": duracao,
                        "modalidade": modalidade,
                        "estado": estado,
                        "departamento_id": dep_opcoes.get(dep_sel) if dep_sel != "— Todos —" else None,
                        "necessidade_ids": [nec_opcoes[n] for n in nec_sel] if necessidades else [],
                    }
                    try:
                        resultado = client.criar_acao(dados)
                        st.success(f"✅ Ação '{resultado['titulo']}' criada com sucesso!")
                    except Exception as e:
                        st.error(f"Erro ao criar: {e}")
                else:
                    st.warning("Preenche o código e o título.")
    except Exception as e:
        st.error(f"Erro ao carregar dados: {e}")
