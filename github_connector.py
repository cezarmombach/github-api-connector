"""
GitHub API Connector - Classe para consumir a API do GitHub
"""

import requests
from typing import Dict, List, Optional, Any


class GitHubConnector:
   
    
    BASE_URL = "https://api.github.com"
    
    def __init__(self, token: Optional[str] = None):
        """
        Inicializa o connector
        
        Args:
            token: Token de acesso pessoal do GitHub (opcional)
        """
        self.session = requests.Session()
        
        self.session.headers.update({
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "GitHub-API-Connector"
        })
        
        if token:
            self.session.headers.update({"Authorization": f"token {token}"})
    
    def _make_request(self, endpoint: str) -> Dict[str, Any]:
        """Faz requisição HTTP e trata erros"""
        url = f"{self.BASE_URL}{endpoint}"
        
        try:
            response = self.session.get(url)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                raise Exception(f"Recurso não encontrado: {endpoint}")
            elif response.status_code == 403:
                raise Exception("Limite de requisições excedido. Use um token ou aguarde.")
            elif response.status_code == 401:
                raise Exception("Token inválido. Verifique suas credenciais.")
            else:
                raise Exception(f"Erro {response.status_code}: {response.text}")
                
        except requests.exceptions.ConnectionError:
            raise Exception("Erro de conexão. Verifique sua internet.")
        except requests.exceptions.Timeout:
            raise Exception("Tempo limite excedido. A API demorou muito para responder.")
    
    def get_user(self, username: str) -> Dict[str, Any]:
        """Busca informações de um usuário do GitHub"""
        return self._make_request(f"/users/{username}")
    
    def get_user_repos(self, username: str, per_page: int = 30) -> List[Dict[str, Any]]:
        """Busca os repositórios de um usuário"""
        return self._make_request(f"/users/{username}/repos?per_page={per_page}")
    
    def get_repo_info(self, owner: str, repo_name: str) -> Dict[str, Any]:
        """Busca informações de um repositório específico"""
        return self._make_request(f"/repos/{owner}/{repo_name}")
    
    def get_repo_commits(self, owner: str, repo_name: str, per_page: int = 10) -> List[Dict[str, Any]]:
        """Busca os últimos commits de um repositório"""
        return self._make_request(f"/repos/{owner}/{repo_name}/commits?per_page={per_page}")