"""
Main - Demonstração do GitHub API Connector
"""

from github_connector import GitHubConnector


def main():
    """Função principal para demonstrar o funcionamento"""
    
    print("=== GitHub API Connector ===\n")
    
    # Inicializa sem token
    github = GitHubConnector()
    
    # Exemplo 1: Buscar usuário
    print("1. Buscando informações do usuário 'octocat'...")
    try:
        user = github.get_user("octocat")
        print(f"   Nome: {user.get('name', 'N/A')}")
        print(f"   Login: {user['login']}")
        print(f"   Repositórios públicos: {user['public_repos']}")
        print(f"   Seguidores: {user['followers']}")
        print(f"   Bio: {user.get('bio', 'Sem bio')}\n")
    except Exception as e:
        print(f"   Erro: {e}\n")
    
    # Exemplo 2: Buscar repositórios
    print("2. Buscando repositórios do 'octocat'...")
    try:
        repos = github.get_user_repos("octocat", per_page=5)
        print(f"   Encontrados {len(repos)} repositórios:")
        for repo in repos[:3]:
            print(f"   - {repo['name']}: {repo.get('description', 'Sem descrição')}")
        print()
    except Exception as e:
        print(f"   Erro: {e}\n")
    
    # Exemplo 3: Buscar commits
    print("3. Buscando últimos commits do repositório 'octocat/Hello-World'...")
    try:
        commits = github.get_repo_commits("octocat", "Hello-World", per_page=3)
        print(f"   Últimos {len(commits)} commits:")
        for commit in commits:
            message = commit['commit']['message'][:60]
            author = commit['commit']['author']['name']
            print(f"   - {author}: {message}...")
    except Exception as e:
        print(f"   Erro: {e}")


if __name__ == "__main__":
    main()