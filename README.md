# Gestão de Formação — Frontend (Streamlit)

Interface web para o sistema de gestão de formação profissional do Município de Vila Verde.

## Sobre

Este frontend foi desenvolvido em **Streamlit** e comunica com o backend REST (FastAPI) através do cliente em `services/api_client.py`.

## Pré-requisitos

- Python 3.10+
- Backend a correr em `http://localhost:8000` (ver repositório `gestao-formacao`)

## Instalação

```bash
# Clone o repositório
git clone https://github.com/halongo-cyber/gestao-formacao-frontend.git
cd gestao-formacao-frontend

# Crie um ambiente virtual (recomendado)
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou: .venv\Scripts\activate  # Windows

# Instale as dependências
pip install -r requirements.txt

# Configure a ligação à API
cp .env.example .env
# Edite .env se o backend estiver noutro endereço/porta
```

## Executar

```bash
streamlit run app.py
```

A aplicação abre automaticamente no browser em `http://localhost:8501`.

## Estrutura

```
├── app.py                  # Página inicial / dashboard
├── pages/                  # Páginas do sistema (multi-page app)
│   ├── 01_👥_Trabalhadores.py
│   ├── 02_📋_Levantamentos.py
│   ├── 03_📚_Ações.py
│   ├── 04_📅_Turmas_Sessões.py
│   ├── 05_📝_Inscrições.py
│   └── 06_📊_Avaliações.py
├── services/
│   └── api_client.py       # Cliente HTTP para a API REST
├── .streamlit/
│   └── config.toml         # Configuração de tema
├── requirements.txt
└── .env.example
```

## Módulos

| Página | Funcionalidade |
|--------|---------------|
| 👥 Trabalhadores | Listar e registar funcionários, definir hierarquia |
| 📋 Levantamentos | Criar inquéritos anuais, submeter respostas com necessidades |
| 📚 Ações | Criar ações de formação ligadas às necessidades |
| 📅 Turmas/Sessões | Calendarizar sessões, criar turmas |
| 📝 Inscrições | Inscrever formandos em turmas |
| 📊 Avaliações | Registar avaliações de aprendizagens, satisfação e transferência |

## Ligação ao Backend

O frontend comunica exclusivamente através da API REST. O endereço é configurado em `.env`:

```
API_BASE_URL=http://localhost:8000/api/v1
```

### Resize a mudanças no backend

- **Adição de campos**: o frontend continua a funcionar (ignora campos desconhecidos). Para usar o novo campo, atualiza `api_client.py` e a página correspondente.
- **Mudanças que quebram o contrato** (ex: renomear campos): requerem atualização do frontend.
- A documentação da API em `http://localhost:8000/docs` reflekte sempre o contrato atual.

## Desenvolvimento

Para adicionar uma nova página:
1. Cria um ficheiro em `pages/` com o prefixo numérico (ex: `07_📜_Certificados.py`)
2. Usa `from services.api_client import client` para aceder à API
3. Adiciona os métodos necessários em `api_client.py`
