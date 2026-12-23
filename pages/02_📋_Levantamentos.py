import streamlit as st
import pandas as pd
from datetime import date
from services.api_client import client

st.set_page_config(page_title="Levantamentos — Gestão de Formação", page_icon="📋")

st.title("📋 Levantamento de Necessidades")
st.markdown("Inquéritos anuais de necessidades de formação promovida por todos os trabalhadores.")

tab1, tab2, tab3 = st.tabs(["📋 Levantamentos", "➕ Novo Levantamento", "📝 Responder Inquérito"])

with tab1:
    st.subheader("Levantamentos Existentes")
    try:
        levantamentos = client.listar_levantamentos()
        if levantamentos:
            df = pd.DataFrame(levantamentos)
            df = df[["id", "ano", "titulo", "data_inicio", "data_fim", "estado"]]
            df.columns = ["ID", "Ano", "Título", "Data Início", "Data Fim", "Estado"]
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("Ainda não existem levantamentos criados.")
    except Exception as e:
        st.error(f"Erro ao carregar: {e}")

with tab2:
    st.subheader("Criar Novo Levantamento")
    with st.form("form_levantamento"):
        col1, col2 = st.columns(2)
        with col1:
            ano = st.number_input("Ano *", min_value=2020, max_value=2100, value=date.today().year)
            titulo = st.text_input("Título *", value=f"Levantamento de Necessidades {date.today().year}")
        with col2:
            data_inicio = st.date_input("Data de Início *")
            data_fim = st.date_input("Data de Fim *")

        descricao = st.text_area("Descrição")
        submitted = st.form_submit_button("Criar Levantamento")

        if submitted:
            if titulo:
                dados = {
                    "ano": ano,
                    "titulo": titulo,
                    "data_inicio": data_inicio.isoformat(),
                    "data_fim": data_fim.isoformat(),
                    "descricao": descricao or None,
                    "estado": "aberto",
                }
                try:
                    resultado = client.criar_levantamento(dados)
                    st.success(f"✅ Levantamento '{resultado['titulo']}' criado!")
                except Exception as e:
                    st.error(f"Erro ao criar: {e}")
            else:
                st.warning("Preenche o título.")

with tab3:
    st.subheader("Responder ao Inquérito")
    try:
        levantamentos = client.listar_levantamentos()
        trabalhadores = client.listar_trabalhadores()

        if not levantamentos:
            st.warning("Não existem levantamentos abertos. Cria um primeiro no separador anterior.")
        elif not trabalhadores:
            st.warning("Não existem trabalhadores registados.")
        else:
            lev_opcoes = {f"{l['titulo']} ({l['ano']})": l["id"] for l in levantamentos}
            trab_opcoes = {t["nome"]: t["id"] for t in trabalhadores}

            lev_sel = st.selectbox("Levantamento *", options=list(lev_opcoes.keys()))
            trab_sel = st.selectbox("Trabalhador *", options=list(trab_opcoes.keys()))

            st.markdown("#### Necessidades de Formação")

            if "necessidades" not in st.session_state:
                st.session_state.necessidades = []

            with st.form("form_necessidade"):
                col1, col2 = st.columns([2, 1])
                with col1:
                    area = st.text_input("Área de formação *")
                    descricao = st.text_area("Descrição da necessidade *")
                    objetivos = st.text_area("Objetivos pretensionados")
                with col2:
                    prioridade = st.selectbox("Prioridade", options=[1, 2, 3], format_func=lambda x: {1: "Baixa", 2: "Média", 3: "Alta"}[x])
                    adicionar = st.form_submit_button("➕ Adicionar Necessidade")

                if adicionar and area and descricao:
                    st.session_state.necessidades.append({
                        "area": area,
                        "descricao": descricao,
                        "objetivos": objetivos or None,
                        "prioridade": prioridade,
                    })
                    st.success("Necessidade adicionada à lista.")

            if st.session_state.necessidades:
                st.markdown("##### Necessidades a submeter:")
                for i, nec in enumerate(st.session_state.necessidades):
                    st.write(f"{i+1}. **{nec['area']}** — {nec['descricao'][:50]}...")

            submeter = st.button("📤 Submeter Resposta", type="primary")

            if submeter:
                if st.session_state.necessidades:
                    try:
                        resposta = client.criar_resposta({
                            "levantamento_id": lev_opcoes[lev_sel],
                            "trabalhador_id": trab_opcoes[trab_sel],
                        })
                        for nec in st.session_state.necessidades:
                            client.criar_necessidade({
                                **nec,
                                "resposta_id": resposta["id"],
                            })
                        st.success("✅ Resposta submetida com sucesso!")
                        st.session_state.necessidades = []
                    except Exception as e:
                        st.error(f"Erro ao submeter: {e}")
                else:
                    st.warning("Adiciona pelo menos uma necessidade antes de submeter.")
    except Exception as e:
        st.error(f"Erro: {e}")
