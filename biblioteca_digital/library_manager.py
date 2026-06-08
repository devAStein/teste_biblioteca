"""Serviços de manipulação de documentos e diretórios da biblioteca.

O módulo concentra as regras de negócio do sistema. A interface de linha de
comando apenas coleta dados do usuário e chama os métodos desta classe.
"""

from __future__ import annotations

import re
import shutil
import unicodedata
import webbrowser
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


SUPPORTED_EXTENSIONS = {
    ".csv",
    ".doc",
    ".docx",
    ".epub",
    ".json",
    ".md",
    ".odt",
    ".pdf",
    ".txt",
    ".xlsx",
}

TEXT_EXTENSIONS = {".csv", ".json", ".md", ".txt"}


class LibraryError(Exception):
    """Erro base para exceções tratáveis do sistema."""


class DocumentNotFoundError(LibraryError):
    """Erro lançado quando o documento solicitado não existe."""


class InvalidDocumentError(LibraryError):
    """Erro lançado quando o documento ou caminho informado é inválido."""


@dataclass(frozen=True)
class DocumentInfo:
    """Representa um documento digital cadastrado na biblioteca."""

    name: str
    extension: str
    year: str
    relative_path: str
    size_bytes: int


class DigitalLibrary:
    """Gerencia documentos digitais organizados por tipo e ano.

    Estrutura padrão adotada:

    biblioteca/
        pdf/
            2024/
                artigo_exemplo.pdf
        epub/
            2023/
                livro_exemplo.epub
        txt/
            2025/
                nota_tecnica.txt
    """

    def __init__(self, root_dir: str | Path = "biblioteca") -> None:
        self.root_dir = Path(root_dir).expanduser().resolve()
        self.root_dir.mkdir(parents=True, exist_ok=True)

    def add_document(
        self,
        source_path: str | Path,
        publication_year: str | int,
        new_name: str | None = None,
    ) -> DocumentInfo:
        """Copia um documento para a biblioteca, organizando por tipo e ano."""
        source = Path(source_path).expanduser().resolve()
        if not source.exists() or not source.is_file():
            raise DocumentNotFoundError("Documento de origem não encontrado.")

        extension = source.suffix.lower()
        self._validate_extension(extension)
        year = self._validate_year(publication_year)

        target_dir = self.root_dir / extension.removeprefix(".") / year
        target_dir.mkdir(parents=True, exist_ok=True)

        filename = self._build_filename(new_name or source.name, extension)
        target_path = self._unique_path(target_dir / filename)
        shutil.copy2(source, target_path)

        return self._to_document_info(target_path)

    def create_document(
        self,
        title: str,
        extension: str,
        publication_year: str | int,
        content: str = "",
    ) -> DocumentInfo:
        """Cria um novo documento textual dentro da biblioteca."""
        normalized_extension = self._normalize_extension(extension)
        self._validate_extension(normalized_extension)
        if normalized_extension not in TEXT_EXTENSIONS:
            raise InvalidDocumentError(
                "A criação direta é permitida apenas para arquivos textuais "
                "(.txt, .md, .csv e .json). Para PDF/ePUB, use adicionar."
            )

        year = self._validate_year(publication_year)
        target_dir = self.root_dir / normalized_extension.removeprefix(".") / year
        target_dir.mkdir(parents=True, exist_ok=True)

        filename = self._build_filename(title, normalized_extension)
        target_path = self._unique_path(target_dir / filename)
        target_path.write_text(content, encoding="utf-8")

        return self._to_document_info(target_path)

    def list_documents(self) -> List[DocumentInfo]:
        """Lista todos os documentos encontrados na biblioteca."""
        documents = []
        for path in self.root_dir.rglob("*"):
            if path.is_file() and not path.name.startswith("."):
                documents.append(self._to_document_info(path))
        return sorted(documents, key=lambda item: item.relative_path.lower())

    def list_grouped_by_type_and_year(self) -> Dict[str, Dict[str, List[DocumentInfo]]]:
        """Agrupa documentos pelo tipo de arquivo e ano de publicação."""
        grouped: Dict[str, Dict[str, List[DocumentInfo]]] = {}
        for document in self.list_documents():
            grouped.setdefault(document.extension, {})
            grouped[document.extension].setdefault(document.year, [])
            grouped[document.extension][document.year].append(document)
        return grouped

    def read_document(self, relative_path: str | Path, max_chars: int = 4000) -> str:
        """Lê documentos textuais ou retorna resumo seguro de arquivos binários."""
        path = self._resolve_inside_library(relative_path)
        if not path.exists() or not path.is_file():
            raise DocumentNotFoundError("Documento não encontrado para leitura.")

        if path.suffix.lower() in TEXT_EXTENSIONS:
            content = path.read_text(encoding="utf-8")
            return content[:max_chars]

        size_kb = path.stat().st_size / 1024
        return (
            f"Arquivo binário: {path.name}\n"
            f"Tipo: {path.suffix.lower()}\n"
            f"Tamanho aproximado: {size_kb:.2f} KB\n"
            "Use a opção 'abrir documento' para visualizar o conteúdo no "
            "aplicativo padrão do sistema."
        )

    def open_document(self, relative_path: str | Path) -> Path:
        """Abre um documento no aplicativo padrão do sistema operacional."""
        path = self._resolve_inside_library(relative_path)
        if not path.exists() or not path.is_file():
            raise DocumentNotFoundError("Documento não encontrado para abertura.")

        webbrowser.open(path.as_uri())
        return path

    def rename_document(
        self,
        relative_path: str | Path,
        new_name: str,
    ) -> DocumentInfo:
        """Renomeia um documento mantendo-o no mesmo diretório."""
        path = self._resolve_inside_library(relative_path)
        if not path.exists() or not path.is_file():
            raise DocumentNotFoundError("Documento não encontrado para renomear.")

        filename = self._build_filename(new_name, path.suffix.lower())
        target_path = path.with_name(filename)
        if target_path.exists():
            raise InvalidDocumentError("Já existe um documento com esse nome.")

        path.rename(target_path)
        return self._to_document_info(target_path)

    def remove_document(self, relative_path: str | Path) -> None:
        """Remove um documento da biblioteca."""
        path = self._resolve_inside_library(relative_path)
        if not path.exists() or not path.is_file():
            raise DocumentNotFoundError("Documento não encontrado para remoção.")
        path.unlink()

    def create_directory(self, relative_path: str | Path) -> Path:
        """Cria um diretório dentro da biblioteca."""
        path = self._resolve_inside_library(relative_path)
        path.mkdir(parents=True, exist_ok=True)
        return path

    def list_directories(self) -> List[str]:
        """Lista todos os diretórios criados dentro da biblioteca."""
        directories = []
        for path in self.root_dir.rglob("*"):
            if path.is_dir():
                directories.append(path.relative_to(self.root_dir).as_posix())
        return sorted(directories, key=str.lower)

    def remove_directory(self, relative_path: str | Path, force: bool = False) -> None:
        """Remove um diretório vazio ou, com força, toda a sua árvore."""
        path = self._resolve_inside_library(relative_path)
        if path == self.root_dir:
            raise InvalidDocumentError("Não é permitido remover a raiz da biblioteca.")
        if not path.exists() or not path.is_dir():
            raise DocumentNotFoundError("Diretório não encontrado para remoção.")

        if force:
            shutil.rmtree(path)
            return
        path.rmdir()

    def _to_document_info(self, path: Path) -> DocumentInfo:
        relative_parts = path.relative_to(self.root_dir).parts
        extension = path.suffix.lower().removeprefix(".") or "sem_extensao"
        year = relative_parts[1] if len(relative_parts) >= 3 else "sem_ano"
        return DocumentInfo(
            name=path.name,
            extension=extension,
            year=year,
            relative_path=path.relative_to(self.root_dir).as_posix(),
            size_bytes=path.stat().st_size,
        )

    def _resolve_inside_library(self, relative_path: str | Path) -> Path:
        path = (self.root_dir / relative_path).resolve()
        try:
            path.relative_to(self.root_dir)
        except ValueError as exc:
            raise InvalidDocumentError(
                "Caminho inválido: use apenas caminhos internos da biblioteca."
            ) from exc
        return path

    @staticmethod
    def _normalize_extension(extension: str) -> str:
        extension = extension.strip().lower()
        if not extension.startswith("."):
            extension = f".{extension}"
        return extension

    @staticmethod
    def _validate_year(year: str | int) -> str:
        year_text = str(year).strip()
        if not re.fullmatch(r"\d{4}", year_text):
            raise InvalidDocumentError("O ano de publicação deve conter 4 dígitos.")
        return year_text

    @staticmethod
    def _validate_extension(extension: str) -> None:
        if extension not in SUPPORTED_EXTENSIONS:
            supported = ", ".join(sorted(SUPPORTED_EXTENSIONS))
            raise InvalidDocumentError(
                f"Extensão não suportada: {extension}. Use: {supported}."
            )

    @classmethod
    def _build_filename(cls, name: str, extension: str) -> str:
        safe_name = cls._safe_filename(Path(name).stem)
        return f"{safe_name}{extension}"

    @staticmethod
    def _safe_filename(name: str) -> str:
        normalized = unicodedata.normalize("NFKD", name)
        ascii_name = normalized.encode("ascii", "ignore").decode("ascii")
        ascii_name = ascii_name.lower().strip()
        ascii_name = re.sub(r"[^a-z0-9_-]+", "_", ascii_name)
        ascii_name = re.sub(r"_+", "_", ascii_name).strip("_")
        return ascii_name or "documento_sem_titulo"

    @staticmethod
    def _unique_path(path: Path) -> Path:
        if not path.exists():
            return path

        counter = 1
        while True:
            candidate = path.with_name(f"{path.stem}_{counter}{path.suffix}")
            if not candidate.exists():
                return candidate
            counter += 1
