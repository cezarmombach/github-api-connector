    # GitHub API Connector

Projeto simples em Python para integração com a API REST do GitHub.

##  Objetivo

Demonstrar conhecimentos em:
- Consumo de APIs REST com Python
- Tratamento de respostas JSON
- Tratamento de erros em requisições HTTP
- Versionamento com Git e GitHub

##  Como usar

### Pré-requisitos
- Python 3.8+
- pip install requests

### Exemplo básico
```python
from github_connector import GitHubConnector

github = GitHubConnector()
usuario = github.get_user("octocat")
print(usuario["name"])