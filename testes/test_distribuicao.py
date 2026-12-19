"""Testes locais. Todos os destinos são temporários."""

from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import unittest
from zipfile import ZipFile

import gerenciar as g


class Distribuicao(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.pasta = Path(self.temp.name)

    def test_estrutura(self):
        g.verificar(g.SOURCE)

    def test_ausencia_de_instrucoes(self):
        copia = self.pasta / "copia"
        shutil.copytree(g.SOURCE, copia, ignore=shutil.ignore_patterns("SKILL.md"))
        with self.assertRaises(ValueError):
            g.verificar(copia)

    def test_nome_incorreto(self):
        copia = self.pasta / "copia"
        shutil.copytree(g.SOURCE, copia)
        p = copia / "SKILL.md"
        p.write_text(p.read_text(encoding="utf-8").replace("name: atalho", "name: outro"), encoding="utf-8")
        with self.assertRaises(ValueError):
            g.verificar(copia)

    def test_copias_e_reinstalacao(self):
        for app, raiz in g.DESTINOS.items():
            g.instalar(app, self.pasta)
            g.instalar(app, self.pasta)
            g.verificar(self.pasta / raiz / "skills" / "atalho")

    def test_preservacao_de_alteracoes(self):
        g.instalar("codex", self.pasta)
        local = self.pasta / ".agents/skills/atalho/SKILL.md"
        original = local.read_bytes() + b"\n# Local\n"
        local.write_bytes(original)
        with self.assertRaises(ValueError):
            g.instalar("codex", self.pasta)
        self.assertEqual(local.read_bytes(), original)

    def test_pacote(self):
        p = self.pasta / "atalho.zip"
        g.empacotar(p)
        with ZipFile(p) as z:
            self.assertEqual(set(z.namelist()), {"atalho/" + x for x in g.ARQUIVOS})
            for x in g.ARQUIVOS:
                self.assertEqual(z.read("atalho/" + x), (g.SOURCE / x).read_bytes())
        with self.assertRaises(ValueError):
            g.empacotar(p)

    def test_pacote_publicado_confere_com_a_skill(self):
        pacote = g.ROOT / "pacotes" / "atalho.zip"
        with ZipFile(pacote) as z:
            self.assertIsNone(z.testzip())
            self.assertCountEqual(z.namelist(), ["atalho/" + x for x in g.ARQUIVOS])
            for nome in g.ARQUIVOS:
                self.assertEqual(z.read("atalho/" + nome), (g.SOURCE / nome).read_bytes(), nome)

    def test_arquivo_inesperado(self):
        copia = self.pasta / "copia"
        shutil.copytree(g.SOURCE, copia)
        (copia / "extra.txt").write_text("exemplo", encoding="utf-8")
        with self.assertRaises(ValueError):
            g.verificar(copia)
