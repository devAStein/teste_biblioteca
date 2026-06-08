"""Testes automatizados do gerenciador de biblioteca digital."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from biblioteca_digital.library_manager import (
    DigitalLibrary,
    DocumentNotFoundError,
    InvalidDocumentError,
)


class TestDigitalLibrary(unittest.TestCase):
    """Valida as principais operações de arquivos e diretórios."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name) / "biblioteca"
        self.source_dir = Path(self.temp_dir.name) / "origem"
        self.source_dir.mkdir()
        self.library = DigitalLibrary(self.root)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def _create_source_file(self, name: str, content: str = "conteúdo") -> Path:
        source = self.source_dir / name
        source.write_text(content, encoding="utf-8")
        return source

    def test_add_document_organizes_by_type_and_year(self) -> None:
        source = self._create_source_file("Artigo IA.txt")

        document = self.library.add_document(source, 2024)

        self.assertEqual(document.extension, "txt")
        self.assertEqual(document.year, "2024")
        self.assertEqual(document.relative_path, "txt/2024/artigo_ia.txt")
        self.assertTrue((self.root / document.relative_path).exists())

    def test_create_and_read_text_document(self) -> None:
        document = self.library.create_document(
            title="Resumo de Pesquisa",
            extension="md",
            publication_year="2025",
            content="# Pesquisa\nDocumento criado pela biblioteca.",
        )

        content = self.library.read_document(document.relative_path)

        self.assertIn("Documento criado", content)
        self.assertEqual(document.relative_path, "md/2025/resumo_de_pesquisa.md")

    def test_list_grouped_by_type_and_year(self) -> None:
        self.library.create_document("Plano", "txt", 2024, "texto")
        self.library.create_document("Notas", "txt", 2025, "texto")
        self.library.create_document("Resumo", "md", 2025, "texto")

        grouped = self.library.list_grouped_by_type_and_year()

        self.assertIn("txt", grouped)
        self.assertIn("2024", grouped["txt"])
        self.assertIn("2025", grouped["txt"])
        self.assertIn("md", grouped)

    def test_rename_document(self) -> None:
        document = self.library.create_document("Nome Antigo", "txt", 2025, "texto")

        renamed = self.library.rename_document(
            document.relative_path,
            "Nome Novo",
        )

        self.assertEqual(renamed.relative_path, "txt/2025/nome_novo.txt")
        self.assertFalse((self.root / document.relative_path).exists())
        self.assertTrue((self.root / renamed.relative_path).exists())

    def test_remove_document(self) -> None:
        document = self.library.create_document("Remover", "txt", 2025, "texto")

        self.library.remove_document(document.relative_path)

        self.assertFalse((self.root / document.relative_path).exists())

    def test_create_list_and_remove_directory(self) -> None:
        self.library.create_directory("temporarios/testes")

        directories = self.library.list_directories()

        self.assertIn("temporarios", directories)
        self.assertIn("temporarios/testes", directories)

        self.library.remove_directory("temporarios", force=True)
        self.assertFalse((self.root / "temporarios").exists())

    def test_invalid_year_raises_error(self) -> None:
        with self.assertRaises(InvalidDocumentError):
            self.library.create_document("Erro", "txt", "25", "conteúdo")

    def test_prevent_path_traversal_outside_library(self) -> None:
        with self.assertRaises(InvalidDocumentError):
            self.library.read_document("../arquivo_fora.txt")

    def test_remove_missing_document_raises_error(self) -> None:
        with self.assertRaises(DocumentNotFoundError):
            self.library.remove_document("txt/2025/inexistente.txt")

    def test_binary_document_read_returns_summary(self) -> None:
        source = self.source_dir / "livro.epub"
        source.write_bytes(b"conteudo-binario")
        document = self.library.add_document(source, 2023)

        summary = self.library.read_document(document.relative_path)

        self.assertIn("Arquivo binário", summary)
        self.assertIn(".epub", summary)


if __name__ == "__main__":
    unittest.main()
