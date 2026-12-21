# Plataforma web DEA + Índice de Sharpe (código da dissertação de mestrado)

Aplicativo web em Django desenvolvido na dissertação **"Desenvolvimento de Plataforma Web para Análise de Portfólios de Investimentos de Empresas do Setor Elétrico, Usando Análise DEA Combinada com Otimização do Índice de Sharpe"**.

- **Autor:** Francisco de Assis Pereira Neto
- **Orientador:** Prof. Dr. Marcelo Azevedo Costa
- **Programa:** Pós-Graduação em Engenharia de Produção (PPGEP), Universidade Federal de Minas Gerais (UFMG)
- **Área de concentração:** Modelagem Estocástica e Simulação

## O que o aplicativo faz

1. Lê as cotações (preço de fechamento ajustado) das empresas do setor elétrico guardadas no banco `db.sqlite3` (originadas do Yahoo Finance).
2. Calcula, para cada empresa, as variáveis da Análise Envoltória de Dados (DEA): **entradas** = beta e volatilidade; **saídas** = três retornos acumulados aninhados.
3. Resolve o modelo DEA (CRS/CCR ou VRS/BCC) por programação linear (PuLP) e seleciona as empresas eficientes (θ = 1).
4. Monta duas carteiras com as empresas eficientes: **DEA(1/N)**, pesos iguais, e **DEA(M)**, máximo índice de Sharpe (aproximado por 4.500 carteiras aleatórias).
5. Simula o desempenho fora da amostra e compara com o **Ibovespa** e com o **IEE** (arquivo `iee.csv`). Gera gráficos (Plotly/Matplotlib) e tabelas, com download em Excel.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `stocks/` | Configuração do projeto Django (`settings.py`, `urls.py`, `wsgi.py`) |
| `stockanalysis/views.py` | Páginas e downloads da aplicação |
| `stockanalysis/wallet.py` | Núcleo do método: `mark_carteira` (DEA, Sharpe, simulação e gráficos) |
| `stockanalysis/pydea/` | Implementação do modelo DEA (`DEAProblem`), adaptada de biblioteca de código aberto |
| `stockanalysis/atualizar_db.py` | Atualização das cotações no banco |
| `stockanalysis/models.py`, `forms.py`, `form.py` | Modelos de dados e formulários |
| `templates/` | Páginas HTML |
| `exemplo.ipynb`, `exemplodea.xlsx` | Exemplo passo a passo e planilha de exemplo |
| `resultado_simu.xlsx`, `resultados_dea_VRS.xlsx` | Resultados das simulações apresentadas na dissertação |
| `iee.csv` | Série do Índice de Energia Elétrica (IEE) |
| `db.sqlite3` | Banco com os preços e dividendos utilizados |

Passo a passo completo em [TUTORIAL.md](TUTORIAL.md).

## Como executar localmente

Requisitos: Python 3.8 (versão de `runtime.txt`) e `pip`.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # opcional; defina as variáveis no ambiente
python manage.py migrate
python manage.py createsuperuser   # cria o usuário de acesso
python manage.py runserver
```

Abra `http://127.0.0.1:8000`. A tela de análise fica em `/app` e exige login.

### Variáveis de ambiente

| Variável | Função | Padrão |
|---|---|---|
| `DJANGO_SECRET_KEY` | Chave secreta do Django | chave de desenvolvimento (não usar em produção) |
| `DJANGO_DEBUG` | `True` ou `False` | `True` |
| `DJANGO_ALLOWED_HOSTS` | Hosts separados por vírgula | `localhost,127.0.0.1,...herokuapp.com` |

O arquivo `stockanalysis/secrets.py` guarda chaves opcionais (por exemplo, do bot de aviso) e **não é versionado**. Nunca grave logins, senhas ou chaves no código nem na dissertação.

## Implantação (Heroku)

O `Procfile` e o `runtime.txt` já estão configurados (`gunicorn stocks.wsgi`). Defina `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False` e `DJANGO_ALLOWED_HOSTS` nas variáveis do serviço.

## Reprodutibilidade dos resultados

- Formação das carteiras: 01/01/2010 a 01/01/2020; simulação fora da amostra até 01/01/2022; taxa livre de risco informada na tela.
- O sorteio das 4.500 carteiras aleatórias depende da semente do gerador; para repetir resultados idênticos, fixe a semente antes da simulação.
- Dados do Yahoo Finance podem ser revisados pela fonte; por isso o banco `db.sqlite3` é parte do material.

## Limitações conhecidas

- Foco no setor elétrico brasileiro e em um único período de simulação.
- Betas negativos ou próximos de zero entram como entrada do DEA sem tratamento específico.
- Consultas SQL usam interpolação de texto com valores vindos de formulários validados; para uso público, migrar para consultas parametrizadas.
- O código é acadêmico e não constitui recomendação de investimento.

## Como citar

PEREIRA NETO, Francisco de Assis. **Plataforma web DEA + Índice de Sharpe**: código da dissertação de mestrado. Belo Horizonte: UFMG, 2026. Disponível em: <https://github.com/SEU-USUARIO/dea-sharpe-setor-eletrico> (DOI: a preencher após o depósito).
