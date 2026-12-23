import streamlit as st

st.set_page_config(
    page_title="Gestão de Formação — Vila Verde",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🎓 Gestão de Formação")
st.markdown("### Município de Vila Verde")

st.markdown("---")

st.markdown(
    """
    Bem-vindo ao sistema de gestão de formação profissional dos trabalhadores municipais.

    #### Funcionalidades disponíveis:

    | Módulo | Descrição |
    |--------|-----------|
    | 👥 **Trabalhadores** | Gestão de funcionários e estrutura hierárquica |
    | 📋 **Levantamentos** | Inquéritos anuais de necessidades de formação |
    | ✅ **Validações** | Aprovação de necessidades pelos superiores hiérarchicos |
    | 📚 **Ações de Formação** | Cursos e ações baseados nas necessidades |
    | 📅 **Sessões e Turmas** | Calendarização e gestão de formandos |
    | 📝 **Presenças** | Registo de assiduidade nas sessões |
    | 📜 **Certificados** | Emissão de certificados de conclusão |
    | 📊 **Avaliações** | aprendizagens, satisfação e transferência |

    #### Como começar:
    1. Seleciona um módulo no menu lateral
    2. Consulta os registos existentes ou cria novos
    3. Os dados são sincronizados com a API central

    ---
    *Sistema desenvolvido para a Câmara Municipal de Vila Verde*
    """
)

# Verificar ligação à API
st.sidebar.markdown("---")
st.sidebar.markdown("### Estado do Sistema")

try:
    from services.api_client import client
    import requests
    response = requests.get(
        client.base_url.replace("/api/v1", "/health"), timeout=5
    )
    if response.status_code == 200:
        st.sidebar.success("🟢 API ligada")
    else:
        st.sidebar.error("🔴 API com erros")
except Exception:
    st.sidebar.error("🔴 API indisponível")
    st.sidebar.caption("Verifica se o backend está a correr em http://localhost:8000")
