# PoC: Simulando AWS Athena Localmente com Trino e Exportando para Excel

Esta Prova de Conceito (PoC) demonstra como provisionar e utilizar um ambiente local gratuito que simula a interface do AWS Athena usando o **Trino** (antigo PrestoSQL) via Docker. O objetivo principal é demonstrar a capacidade de se conectar a esse ambiente utilizando Python, popular dados de teste em memória e, através de uma query (simulando uma query do Athena), extrair os resultados e salvá-los automaticamente em uma planilha do Excel.

## 🛠️ Tecnologias Utilizadas

*   **Trino**: Motor de query de alta performance, compatível com a interface do AWS Athena (o Athena usa o Presto/Trino por baixo dos panos). Usaremos o conector "Memory" para testes rápidos.
*   **Docker & Docker Compose**: Para provisionar o contêiner do Trino facilmente sem precisar configurar JVM ou instalar binários na máquina local.
*   **Python 3**: Para criar o script de conexão, inserção e consulta de dados.
*   **Bibliotecas Python**:
    *   `trino[sqlalchemy]`: Cliente oficial para comunicação com o Trino.
    *   `pandas`: Para a manipulação dos dados via DataFrames após a consulta.
    *   `openpyxl`: Motor de gravação de arquivos Excel utilizado pelo Pandas.
    *   `sqlalchemy`: Módulo de SQL utilizado implicitamente pelo Pandas como boa prática de conexão via dialecto suportado pelo Trino.

## 📁 Estrutura do Projeto

```text
poc-athena/
├── docker-compose.yml              # Configuração do contêiner Docker do Trino
├── trino-conf/                     # Configurações do Trino
│   └── catalog/
│       └── memory.properties       # Configuração para criar o catálogo de memória (memory)
├── poc_athena.py                   # Script principal da PoC em Python
├── requirements.txt                # Dependências do Python
└── README.md                       # Este arquivo
```

## 🚀 Como Executar a PoC

Siga os passos abaixo, via terminal, para rodar todo o fluxo da prova de conceito:

### 1. Subir o ambiente do Trino (Simulador do Athena)
Certifique-se de ter o Docker e o `docker-compose` instalados em sua máquina e a porta `8080` liberada. Na raiz deste projeto, execute:

```bash
docker compose up -d
# Caso exija permissão (Linux): sudo docker compose up -d
```
*O Trino criará automaticamente o catálogo de memória segundo as configurações expostas em `./trino-conf`.*

### 2. Configurar o ambiente virtual Python
Ainda no diretório da PoC, crie o ambiente virtual e instale as dependências:

```bash
# Cria o ambiente virtual
python3 -m venv .venv

# Ativa o ambiente
source .venv/bin/activate

# Instala todas as bibliotecas requeridas
pip install -r requirements.txt
```

### 3. Rodar o Script da PoC
Com os contêineres e dependências ativas, rode o script Python:

```bash
python poc_athena.py
```

### 📝 O que o script faz exatamente?
Ao ser executado, o pipeline irá realizar a seguinte sequência de eventos (registrados via console):

1.  **Conexão**: Se conecta ao banco *localhost:8080* utilizando o `catalog` configurado como `memory`.
2.  **Preparação**: Cria o Schema e a Tabela de `vendas` se elas não existirem (e garante dropando, caso seja reexecução).
3.  **População (ETL Fake)**: Insere 3 linhas em memória simulando vendas de periféricos de computador.
4.  **Consulta (Athena Mock)**: Roda a query analítica `SELECT * FROM memory.default.vendas WHERE quantidade > 1`.
5.  **Exportação**: Extrai esse resultado através do `pandas` e salva o DataFrame resultante no arquivo local `resultado_athena.xlsx`.

## 📌 Status
Ao fim da execução, deverá surgir um arquivo chamado **`resultado_athena.xlsx`** contendo os resultados consolidados na mesma pasta de execução.
