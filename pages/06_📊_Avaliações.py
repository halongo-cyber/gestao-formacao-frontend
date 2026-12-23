import streamlit as st
import pandas as pd
from datetime import date
from services.api_client import client

st.set_page_config(page_title="Avaliações — Gestão de Formação", page_icon="📊")

st.title("📊 Avaliações")
st.markdown("Avaliação das aprendizagens, satisfação dos formandos e transferência de conhecimentos.")

tab1, tab2 = st.tabs(["📋 Listar Avaliações", "➕ Nova Avaliação"])

with tab1:
    st.subheader("Avaliações Registadas")
    try:
        avaliacoes = client.listar_avaliacoes()
        if avaliacoes:
            df = pd.DataFrame(avaliacoes)
            cols = ["id", "tipo", "data", "classificacao_global", "nota_pos_teste"]
            df = df[[c for c in cols if c in df.columns]]
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.caption(f"Total: {len(avaliacoes)} avaliações")
        else:
            st.info("Ainda não existem avaliações registadas.")
    except Exception as e:
        st.error(f"Erro ao carregar: {e}")

with tab2:
    st.subheader("Nova Avaliação")
    try:
        inscricoes = client.listar_inscricoes()
        trabalhadores = client.listar_trabalhadores()

        if not inscricoes:
            st.warning("Não existem inscrições. Cria primeiro inscrições na página de Inscrições.")
        else:
            trab_map = {t["id"]: t["nome"] for t in trabalhadores}
            insc_opcoes = {
                f"Inscrição #{i['id']} — {trab_map.get(i['trabalhador_id'], 'N/A')}": i
                for i in inscricoes
            }

            tipo = st.selectbox(
                "Tipo de Avaliação *",
                options=["aprendizagens", "satisfacao", "transferencia"],
                format_func=lambda x: {
                    "aprendizagens": "📖 Aprendizagens (pré/pós-teste)",
                    "satisfacao": "😊 Satisfação do Formando",
                    "transferencia": "🔄 Transferência de Conhecimentos",
                }[x],
            )

            insc_sel = st.selectbox("Inscrição *", options=list(insc_opcoes.keys()))
            insc_data = insc_opcoes[insc_sel]
            data_aval = st.date_input("Data da Avaliação *", value=date.today())

            with st.form("form_avaliacao"):
                if tipo == "aprendizagens":
                    st.markdown("##### Avaliação de Aprendizagens")
                    col1, col2 = st.columns(2)
                    with col1:
                        nota_pre = st.number_input("Nota Pré-teste (0-20)", min_value=0.0, max_value=20.0, value=0.0)
                    with col2:
                        nota_pos = st.number_input("Nota Pós-teste (0-20)", min_value=0.0, max_value=20.0, value=0.0)
                    dados_extra = {"nota_pre_teste": nota_pre, "nota_pos_teste": nota_pos}

                elif tipo == "satisfacao":
                    st.markdown("##### Avaliação de Satisfação (1-5)")
                    col1, col2 = st.columns(2)
                    with col1:
                        c_conteudos = st.slider("Conteúdos", 1, 5, 3)
                        c_formador = st.slider("Formador", 1, 5, 3)
                    with col2:
                        c_instalacoes = st.slider("Instalações", 1, 5, 3)
                        c_global = st.slider("Classificação Global", 1, 5, 3)
                    comentarios = st.text_area("Comentários e sugestões")
                    dados_extra = {
                        "classificacao_conteudos": c_conteudos,
                        "classificacao_formador": c_formador,
                        "classificacao_instalacoes": c_instalacoes,
                        "classificacao_global": c_global,
                        "comentarios": comentarios or None,
                    }

                else:
                    st.markdown("##### Transferência de Conhecimentos")
                    aplicacao = st.slider("Aplicação prática no posto de trabalho (1-5)", 1, 5, 3)
                    impacto = st.text_area("Impacto no trabalho desenvolvido")
                    data_transf = st.date_input("Data de avaliação da transferência")
                    dados_extra = {
                        "aplicacao_pratica": aplicacao,
                        "impacto_trabalho": impacto or None,
                        "data_avaliacao_transferencia": data_transf.isoformat(),
                    }

                submitted = st.form_submit_button("Registar Avaliação")

                if submitted:
                    dados = {
                        "tipo": tipo,
                        "data": data_aval.isoformat(),
                        "inscricao_id": insc_data["id"],
                        "trabalhador_id": insc_data["trabalhador_id"],
                        **dados_extra,
                    }
                    try:
                        resultado = client.criar_avaliacao(dados)
                        st.success(f"✅ Avaliação registada com sucesso (ID: {resultado['id']})!")
                    except Exception as e:
                        st.error(f"Erro ao registar: {e}")
    except Exception as e:
        st.error(f"Erro: {e}")
