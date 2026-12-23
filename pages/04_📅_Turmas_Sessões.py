import streamlit as st
import pandas as pd
from services.api_client import client

st.set_page_config(page_title="Turmas e Sessões — Gestão de Formação", page_icon="📅")

st.title("📅 Turmas e Sessões")
st.markdown("Calendarização de sessões e gestão de turmas de formandos.")

tab1, tab2, tab3 = st.tabs(["👥 Turmas", "➕ Nova Turma", "📅 Sessões"])

with tab1:
    st.subheader("Turmas Existentes")
    try:
        turmas = client.listar_turmas()
        acoes = {a["id"]: a["titulo"] for a in client.listar_acoes()}
        if turmas:
            df = pd.DataFrame(turmas)
            df["acao"] = df["acao_id"].map(acoes)
            cols = ["id", "codigo", "nome", "acao", "data_inicio", "data_fim", "numero_maximo_formandos"]
            df = df[[c for c in cols if c in df.columns]]
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Ainda não existem turmas criadas.")
    except Exception as e:
        st.error(f"Erro ao carregar: {e}")

with tab2:
    st.subheader("Criar Nova Turma")
    try:
        acoes_list = client.listar_acoes()
        if not acoes_list:
            st.warning("Cria primeiro uma ação de formação.")
        else:
            acao_opcoes = {a["titulo"]: a["id"] for a in acoes_list}
            with st.form("form_turma"):
                col1, col2 = st.columns(2)
                with col1:
                    codigo = st.text_input("Código da Turma *", placeholder="EX: T-2025-001")
                    nome = st.text_input("Nome da Turma")
                    acao_sel = st.selectbox("Ação de Formação *", options=list(acao_opcoes.keys()))
                with col2:
                    data_inicio = st.date_input("Data de Início")
                    data_fim = st.date_input("Data de Fim")
                    max_formandos = st.number_input("Máx. Formandos", min_value=1, value=20)

                submitted = st.form_submit_button("Criar Turma")

                if submitted:
                    if codigo:
                        dados = {
                            "codigo": codigo,
                            "nome": nome or None,
                            "acao_id": acao_opcoes[acao_sel],
                            "data_inicio": data_inicio.isoformat() if data_inicio else None,
                            "data_fim": data_fim.isoformat() if data_fim else None,
                            "numero_maximo_formandos": max_formandos,
                        }
                        try:
                            resultado = client.criar_turma(dados)
                            st.success(f"✅ Turma '{resultado['codigo']}' criada!")
                        except Exception as e:
                            st.error(f"Erro ao criar: {e}")
                    else:
                        st.warning("Preenche o código da turma.")
    except Exception as e:
        st.error(f"Erro: {e}")

with tab3:
    st.subheader("Sessões Calendarizadas")
    try:
        sessoes = client.listar_sessoes()
        if sessoes:
            acoes = {a["id"]: a["titulo"] for a in client.listar_acoes()}
            df = pd.DataFrame(sessoes)
            df["acao"] = df["acao_id"].map(acoes)
            cols = ["id", "data", "hora_inicio", "hora_fim", "local", "formador", "acao"]
            df = df[[c for c in cols if c in df.columns]]
            df.columns = ["ID", "Data", "Início", "Fim", "Local", "Formador", "Ação"][:len(df.columns)]
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Ainda não existem sessões calendarizadas.")
    except Exception as e:
        st.error(f"Erro ao carregar: {e}")

    st.markdown("---")
    st.subheader("➕ Nova Sessão")
    try:
        acoes_list = client.listar_acoes()
        turmas_list = client.listar_turmas()
        if acoes_list:
            acao_opcoes = {a["titulo"]: a["id"] for a in acoes_list}
            turma_opcoes = {t["codigo"]: t["id"] for t in turmas_list}

            with st.form("form_sessao"):
                col1, col2, col3 = st.columns(3)
                with col1:
                    data = st.date_input("Data *")
                    hora_inicio = st.text_input("Hora Início *", value="09:00")
                    hora_fim = st.text_input("Hora Fim *", value="17:00")
                with col2:
                    acao_sel = st.selectbox("Ação *", options=list(acao_opcoes.keys()))
                    turma_sel = st.selectbox("Turma", options=["— Nenhuma —"] + list(turma_opcoes.keys()))
                with col3:
                    local = st.text_input("Local")
                    formador = st.text_input("Formador")

                conteudos = st.text_area("Conteúdos a abordar")
                submitted = st.form_submit_button("Calendarizar Sessão")

                if submitted:
                    dados = {
                        "data": data.isoformat(),
                        "hora_inicio": hora_inicio,
                        "hora_fim": hora_fim,
                        "local": local or None,
                        "formador": formador or None,
                        "conteudos_abordados": conteudos or None,
                        "acao_id": acao_opcoes[acao_sel],
                        "turma_id": turma_opcoes.get(turma_sel) if turma_sel != "— Nenhuma —" else None,
                    }
                    try:
                        resultado = client.criar_sessao(dados)
                        st.success(f"✅ Sessão calendarizada para {resultado['data']}!")
                    except Exception as e:
                        st.error(f"Erro ao criar: {e}")
    except Exception as e:
        st.error(f"Erro: {e}")
