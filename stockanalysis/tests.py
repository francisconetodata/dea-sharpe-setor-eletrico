"""Testes simples do acesso ao banco. Execute: python manage.py test"""
import sqlite3
from django.test import SimpleTestCase

from .db import CAMINHO_DB, conectar, marcadores


class DbTests(SimpleTestCase):
    def test_marcadores_um_ativo(self):
        self.assertEqual(marcadores(['CMIG4']), '?')

    def test_marcadores_varios_ativos(self):
        self.assertEqual(marcadores(['A', 'B', 'C']), '?, ?, ?')

    def test_marcadores_lista_vazia(self):
        with self.assertRaises(ValueError):
            marcadores([])

    def test_conexao_independe_do_diretorio(self):
        self.assertTrue(CAMINHO_DB.is_absolute())
        if CAMINHO_DB.exists():
            conn = conectar()
            self.assertIsInstance(conn, sqlite3.Connection)
            conn.close()

    def test_consulta_parametrizada_com_um_ativo(self):
        conn = sqlite3.connect(':memory:')
        conn.execute('create table s (simbolo text)')
        conn.execute("insert into s values ('CMIG4')")
        sql = f'select count(*) from s where simbolo in ({marcadores(["CMIG4"])})'
        self.assertEqual(conn.execute(sql, ['CMIG4']).fetchone()[0], 1)
