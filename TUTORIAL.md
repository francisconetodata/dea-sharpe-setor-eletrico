# Tutorial de uso

Guia passo a passo para instalar e usar a plataforma, escrito para quem nunca viu o projeto.

## 1. Instalação (uma vez)

1. Instale o **Python 3.8** (ou compatível) e o **Git**.
2. Baixe o projeto e entre na pasta:
   ```bash
   git clone https://github.com/SEU-USUARIO/dea-sharpe-setor-eletrico.git
   cd dea-sharpe-setor-eletrico
   ```
3. Crie o ambiente e instale as dependências:
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Prepare o banco e o seu usuário:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. (Opcional) Confira se tudo está certo: `python manage.py test`.

## 2. Iniciar o aplicativo

```bash
python manage.py runserver
```
Abra `http://127.0.0.1:8000` no navegador e entre com o usuário criado. Para encerrar, pressione `Ctrl+C` no terminal.

## 3. Montar e comparar carteiras (tela `/app`)

Preencha os campos:

| Campo | O que informar | Valor usado na dissertação |
|---|---|---|
| Data inicial | Início do período de formação | 01/01/2010 |
| Data final | Fim da formação (os dados até aqui escolhem as ações) | 01/01/2020 |
| Data de simulação | Fim da avaliação fora da amostra | 01/01/2022 |
| Método DEA | **CRS** (retornos constantes) ou **VRS** (variáveis) | VRS na Simulação 1, CRS na 2 |
| Empresas | Ações do setor elétrico a avaliar | 44 a 48 ativos |
| Taxa livre de risco | Número absoluto ao ano (0,02 = 2%) | 0,02 |

Clique em enviar e aguarde. O cálculo pode levar alguns minutos, porque sorteia 4.500 carteiras.

## 4. Ler os resultados

1. **Tabela de eficiência DEA**: cada empresa recebe um escore. Escore 1 significa eficiente.
2. **Empresas selecionadas**: as eficientes, que entram nas carteiras.
3. **Pesos**: a carteira de máximo Sharpe (DEA(M)) e a de pesos iguais (DEA(1/N)).
4. **Período de formação**: evolução de R$ 1,00 nas carteiras e no Ibovespa, com os índices de Sharpe.
5. **Fora da amostra**: o resultado que importa para avaliar o método. Compare o valor final das carteiras com o Ibovespa e o IEE.

Há botões para baixar tabelas em Excel.

## 5. Outras funções

- **Sobre / pacotes** (`/sobre`): versões das bibliotecas usadas.
- **Base de dados** (`/downloadbase`): lista as empresas, o período e a quantidade de dados disponíveis.
- **Download de preços** (`/downloadp`): baixa os preços ajustados das empresas escolhidas.
- **Exemplo de DEA** (`/exemplodea`) e **envio de planilha** (`/uploadfile`): rodam o DEA com uma planilha sua, no modelo de `exemplodea.xlsx`.

## 6. Repetir exatamente um resultado

O sorteio das carteiras muda a cada execução. Para repetir, use a semente no código:
```python
from stockanalysis.wallet import mark_carteira
mark_carteira(tickers, '2010-01-01', '2020-01-01', 0.02, 'CRS', '2022-01-01', semente=42)
```
O caderno `exemplo.ipynb` mostra o passo a passo fora do site.

## 7. Atualizar os preços

Os preços ficam em `db.sqlite3`. Para atualizar: `python -m stockanalysis.atualizar_db` (precisa de internet e do pacote `yahoo_fin`). Faça uma cópia do banco antes. Atualizar muda os resultados em relação aos da dissertação.

## 8. Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| `ModuleNotFoundError` | Ambiente não ativado | Ative o `.venv` e rode `pip install -r requirements.txt` |
| Erro de pacote ao instalar | Python muito novo | Use Python 3.8 |
| Página pede login | Normal | Entre com o usuário do passo 1.4 |
| Lista de empresas vazia | Banco ausente | Confirme que `db.sqlite3` está na raiz |
| Resultados diferentes dos da tese | Sorteio ou dados atualizados | Use a semente e o banco original |

Aviso: ferramenta acadêmica; não é recomendação de investimento.
