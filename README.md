# Workshop Airflow ao Vivo

Projeto de orquestração de pipelines de dados utilizando **Apache Airflow** gerenciado localmente via **Astro CLI** e **Docker**.

## Pré-requisitos

- **Python** `>= 3.12`
- **Poetry** (gerenciamento de dependências via `pyproject.toml`)
- **Docker** com o plugin **Buildx** (`docker-buildx`) habilitado para suporte ao BuildKit
- **Astro CLI**

### Nota para Linux / Arch (CachyOS)
As imagens mais recentes do Astro Runtime utilizam instruções `--mount` no build, exigindo o plugin **Buildx**:

```bash
sudo pacman -S docker-buildx

```markdown
# Workshop Airflow ao Vivo

Projeto de orquestração de pipelines de dados utilizando **Apache Airflow** gerenciado localmente via **Astro CLI** e **Docker**.

## Pré-requisitos

- **Python** `>= 3.12`
- **Poetry** (gerenciamento de dependências via `pyproject.toml`)
- **Docker** com o plugin **Buildx** (`docker-buildx`) habilitado para suporte ao BuildKit
- **Astro CLI**

### Nota para Linux / Arch (CachyOS)
As imagens mais recentes do Astro Runtime utilizam instruções `--mount` no build, exigindo o plugin **Buildx**:

```bash
sudo pacman -S docker-buildx

```

Ative o BuildKit no `/etc/docker/daemon.json` se ainda não estiver habilitado:

```json
{
  "features": {
    "buildkit": true
  }
}

```

Reinicie o serviço do Docker:

```bash
sudo systemctl restart docker

```

## Estrutura do Projeto

```text
workshop-airflow-aovivo/
├── .astro/                  # Configurações internas do Astro CLI
├── .vscode/                 # Configurações do editor
├── dags/                    # DAGs do Apache Airflow
├── include/                 # Arquivos auxiliares e scripts de apoio
├── plugins/                 # Plugins customizados do Airflow
├── tests/
│   └── dags/                # Testes automatizados das DAGs
├── .dockerignore
├── .env                     # Variáveis de ambiente locais
├── .gitignore
├── .python-version
├── airflow_settings.yaml    # Configurações locais (conexões, variáveis, pools)
├── Dockerfile               # Imagem base do Astro Runtime
├── packages.txt             # Pacotes do sistema operacional (apt)
├── pyproject.toml           # Metadados e dependências Poetry
├── requirements.txt         # Dependências Python instaladas no container
└── README.md

```

## Como Executar Localmente

1. **Clone o repositório:**
```bash
git clone [https://github.com/well0x01/workshop-airflow-aovivo.git](https://github.com/well0x01/workshop-airflow-aovivo.git)
cd workshop-airflow-aovivo

```


2. **(Se estiver criando o projeto do zero) Inicialize o Astro CLI na pasta:**
```bash
astro dev init

```


3. **Inicie o ambiente com o Astro CLI:**
```bash
astro dev start

```


4. **Verifique o status dos containers:**
```bash
astro dev ps

```


5. **Acesse os serviços locais:**
* **Airflow UI:** `http://workshop-airflow-aovivo.localhost:6563` *(ou a URL exibida no seu terminal)*
* **Postgres DB:** `postgresql://localhost:5432/postgres` (usuário/senha padrão: `postgres` / `postgres`)



## Comandos Úteis

| Comando | Descrição |
| --- | --- |
| `astro dev init` | Inicializa a estrutura padrão de um projeto Airflow com o Astro CLI |
| `astro dev start` | Constrói a imagem e sobe todos os serviços do Airflow |
| `astro dev ps` | Lista o status dos containers do projeto |
| `astro dev stop` | Para os containers sem removê-los |
| `astro dev kill` | Para e remove os containers do ambiente local |

