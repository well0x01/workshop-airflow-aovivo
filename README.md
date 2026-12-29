# Workshop Airflow ao Vivo — Pipeline de Captura de Pokémon

Pipeline de engenharia de dados end-to-end que consome uma API de Pokémon, valida o schema dos registros com **Pydantic**, orquestra a execução agendada via **Apache Airflow** (gerenciado localmente com **Astro CLI** e **Docker**) e persiste os dados em um banco **PostgreSQL**.

![Execução da DAG capturar_pokemon e tabela pokemons no PostgreSQL](docs/assets/projeto_pokemon.png)

## Arquitetura e Fluxo do Pipeline

```text
API de Pokémon ──► Validação (Pydantic) ──► Orquestração (Airflow DAG) ──► PostgreSQL (public.pokemons)
```

1. **Extração:** Consome os dados de um Pokémon a partir da API.
2. **Validação:** Garante tipagem e integridade do payload utilizando **Pydantic**.
3. **Orquestração:** Executado pela DAG `capturar_pokemon` com agendamento a cada minuto (`* * * * *`).
4. **Carga:** Persiste os registros validados na tabela `pokemons` no PostgreSQL.

## Modelo de Dados (`public.pokemons`)

| Coluna | Descrição | Exemplo |
| :--- | :--- | :--- |
| `id` | Identificador único (chave primária) | `1` |
| `name` | Nome do Pokémon | `spoink` |
| `type` | Tipo(s) do Pokémon | `psychic`, `water, dark` |
| `created_at` | Timestamp de inserção no banco | `2026-12-29 18:52:03.954` |

## Stack e Pré-requisitos

- **Python** `>= 3.12`
- **Pydantic** (validação de dados)
- **Apache Airflow** (via **Astro CLI**)
- **PostgreSQL**
- **Poetry** (`pyproject.toml`)
- **Docker** com plugin **Buildx** (`docker-buildx`) habilitado para BuildKit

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
├── dags/                    # DAGs do Apache Airflow (ex.: capturar_pokemon)
├── docs/
│   └── assets/              # Imagens e evidências do projeto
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
   - **Airflow UI:** `http://workshop-airflow-aovivo.localhost:6563` *(ou a URL exibida no seu terminal)*
   - **Postgres DB:** `postgresql://localhost:5432/postgres` (usuário/senha padrão: `postgres` / `postgres`)

6. **Acompanhe a DAG e os dados:**
   - Na interface do Airflow, ative e monitore a DAG **`capturar_pokemon`** (agendada com cron `* * * * *`).
   - Conecte-se ao PostgreSQL (via DBeaver ou outro cliente SQL) e consulte a tabela `public.pokemons`:
     ```sql
     SELECT id, name, type, created_at
     FROM public.pokemons
     ORDER BY created_at DESC;
     ```

## Comandos Úteis

| Comando | Descrição |
| :--- | :--- |
| `astro dev init` | Inicializa a estrutura padrão de um projeto Airflow com o Astro CLI |
| `astro dev start` | Constrói a imagem e sobe todos os serviços do Airflow |
| `astro dev start --no-cache` | Reconstrói a imagem do zero sem cache |
| `astro dev ps` | Lista o status dos containers do projeto |
| `astro dev stop` | Para os containers sem removê-los |
| `astro dev kill` | Para e remove os containers do ambiente local |

## Status do Projeto

- [x] Configuração inicial do repositório e Poetry (`pyproject.toml`)
- [x] Inicialização do ambiente com Astro CLI (`astro dev init`)
- [x] Ambiente local do Airflow em execução (Docker + Buildx)
- [x] Criação da DAG `capturar_pokemon` com agendamento (`* * * * *`)
- [x] Validação dos dados da API com **Pydantic**
- [x] Persistência dos registros no **PostgreSQL** (`public.pokemons`)
- [x] Documentação e captura de tela adicionadas ao `README.md`