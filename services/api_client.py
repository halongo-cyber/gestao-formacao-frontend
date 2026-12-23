"""Cliente HTTP para comunicar com a API REST de Gestão de Formação."""

import os
from typing import Optional, List, Dict, Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api/v1")


class ApiClient:
    """Cliente para os endpoints da API de Gestão de Formação."""

    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url.rstrip("/")

    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Any:
        response = requests.get(f"{self.base_url}{endpoint}", params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    def _post(self, endpoint: str, data: Dict) -> Any:
        response = requests.post(f"{self.base_url}{endpoint}", json=data, timeout=10)
        response.raise_for_status()
        return response.json()

    def _put(self, endpoint: str, data: Dict) -> Any:
        response = requests.put(f"{self.base_url}{endpoint}", json=data, timeout=10)
        response.raise_for_status()
        return response.json()

    def _delete(self, endpoint: str) -> None:
        response = requests.delete(f"{self.base_url}{endpoint}", timeout=10)
        response.raise_for_status()

    # ---------- Departamentos ----------
    def listar_departamentos(self) -> List[Dict]:
        return self._get("/departamentos/")

    def criar_departamento(self, dados: Dict) -> Dict:
        return self._post("/departamentos/", dados)

    # ---------- Trabalhadores ----------
    def listar_trabalhadores(self) -> List[Dict]:
        return self._get("/trabalhadores/")

    def obter_trabalhador(self, id: int) -> Dict:
        return self._get(f"/trabalhadores/{id}")

    def criar_trabalhador(self, dados: Dict) -> Dict:
        return self._post("/trabalhadores/", dados)

    def atualizar_trabalhador(self, id: int, dados: Dict) -> Dict:
        return self._put(f"/trabalhadores/{id}", dados)

    # ---------- Levantamentos ----------
    def listar_levantamentos(self) -> List[Dict]:
        return self._get("/levantamentos/")

    def criar_levantamento(self, dados: Dict) -> Dict:
        return self._post("/levantamentos/", dados)

    def listar_respostas(self, levantamento_id: Optional[int] = None) -> List[Dict]:
        params = {"levantamento_id": levantamento_id} if levantamento_id else None
        return self._get("/respostas-levantamento/", params=params)

    def criar_resposta(self, dados: Dict) -> Dict:
        return self._post("/respostas-levantamento/", dados)

    # ---------- Necessidades ----------
    def listar_necessidades(self, resposta_id: Optional[int] = None) -> List[Dict]:
        params = {"resposta_id": resposta_id} if resposta_id else None
        return self._get("/necessidades/", params=params)

    def criar_necessidade(self, dados: Dict) -> Dict:
        return self._post("/necessidades/", dados)

    # ---------- Validações ----------
    def listar_validacoes_pendentes(self, validador_id: Optional[int] = None) -> List[Dict]:
        params = {"validador_id": validador_id} if validador_id else None
        return self._get("/validacoes/pendentes/", params=params)

    def criar_validacao(self, dados: Dict) -> Dict:
        return self._post("/validacoes/", dados)

    # ---------- Ações de Formação ----------
    def listar_acoes(self) -> List[Dict]:
        return self._get("/acoes/")

    def obter_acao(self, id: int) -> Dict:
        return self._get(f"/acoes/{id}/")

    def criar_acao(self, dados: Dict) -> Dict:
        return self._post("/acoes/", dados)

    # ---------- Turmas ----------
    def listar_turmas(self) -> List[Dict]:
        return self._get("/turmas/")

    def criar_turma(self, dados: Dict) -> Dict:
        return self._post("/turmas/", dados)

    # ---------- Sessões ----------
    def listar_sessoes(self) -> List[Dict]:
        return self._get("/sessoes/")

    def criar_sessao(self, dados: Dict) -> Dict:
        return self._post("/sessoes/", dados)

    # ---------- Inscrições ----------
    def listar_inscricoes(self, turma_id: Optional[int] = None) -> List[Dict]:
        params = {"turma_id": turma_id} if turma_id else None
        return self._get("/inscricoes/", params=params)

    def criar_inscricao(self, dados: Dict) -> Dict:
        return self._post("/inscricoes/", dados)

    # ---------- Materiais ----------
    def listar_materiais(self) -> List[Dict]:
        return self._get("/materiais/")

    def criar_material(self, dados: Dict) -> Dict:
        return self._post("/materiais/", dados)

    # ---------- Presenças ----------
    def criar_folha_presencas(self, dados: Dict) -> Dict:
        return self._post("/folhas-presencas/", dados)

    def registar_presenca(self, dados: Dict) -> Dict:
        return self._post("/presencas/", dados)

    def obter_presencas_sessao(self, sessao_id: int) -> List[Dict]:
        return self._get(f"/sessoes/{sessao_id}/presencas/")

    # ---------- Certificados ----------
    def listar_certificados(self) -> List[Dict]:
        return self._get("/certificados/")

    def criar_certificado(self, dados: Dict) -> Dict:
        return self._post("/certificados/", dados)

    # ---------- Avaliações ----------
    def listar_avaliacoes(self) -> List[Dict]:
        return self._get("/avaliacoes/")

    def criar_avaliacao(self, dados: Dict) -> Dict:
        return self._post("/avaliacoes/", dados)


# Instância global para uso nas páginas
client = ApiClient()
