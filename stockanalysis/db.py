"""Acesso ao banco SQLite do projeto.

Centraliza a conexão (independente do diretório de execução) e a montagem de
consultas parametrizadas, evitando concatenar valores de formulários no SQL.
"""
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CAMINHO_DB = BASE_DIR / 'db.sqlite3'


def conectar():
    """Abre uma conexão com o db.sqlite3 na raiz do projeto."""
    return sqlite3.connect(str(CAMINHO_DB))


def marcadores(valores):
    """Retorna '?, ?, ?' com um marcador por valor (para cláusulas IN).

    Funciona com um único valor, caso em que ``tuple(x)`` do Python geraria
    uma vírgula sobrando e um erro de SQL.
    """
    valores = list(valores)
    if not valores:
        raise ValueError('A lista de ativos não pode ser vazia.')
    return ', '.join('?' for _ in valores)
