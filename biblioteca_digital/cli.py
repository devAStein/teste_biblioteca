"""Interface de linha de comando do sistema de biblioteca digital."""

from __future__ import annotations

from pathlib import Path

from biblioteca_digital.library_manager import DigitalLibrary, LibraryError


MENU = """
================ BIBLIOTECA DIGITAL ================
1  - Listar documentos por tipo e ano
2  - Adicionar documento existente
3  - Criar documento textual
4  - Ler documento
5  - Abrir documento
6  - Renomear documento
7  - Remover documento
8  - Criar diretório
9  - Listar diretórios
10 - Remover diretório
0  - Sair
=====================================================
"""


def run_cli(library: DigitalLibrary | None = None) -> None:
    """Executa o menu interativo do sistema."""
    digital_library = library or DigitalLibrary()

    while True:
        print(MENU)
        option = input("Escolha uma opção: ").strip()

        try:
            if option == "1":
                show_documents(digital_library)
            elif option == "2":
                add_document(digital_library)
            elif option == "3":
                create_document(digital_library)
            elif option == "4":
                read_document(digital_library)
            elif option == "5":
                open_document(digital_library)
            elif option == "6":
                rename_document(digital_library)
            elif option == "7":
                remove_document(digital_library)
            elif option == "8":
                create_directory(digital_library)
            elif option == "9":
                show_directories(digital_library)
            elif option == "10":
                remove_directory(digital_library)
            elif option == "0":
                print("Sistema finalizado.")
                break
            else:
                print("Opção inválida. Tente novamente.")
        except LibraryError as error:
            print(f"Erro: {error}")
        except OSError as error:
            print(f"Erro operacional: {error}")


def show_documents(library: DigitalLibrary) -> None:
    """Exibe documentos agrupados por extensão e ano."""
    grouped_documents = library.list_grouped_by_type_and_year()
    if not grouped_documents:
        print("Nenhum documento cadastrado.")
        return

    for extension, years in grouped_documents.items():
        print(f"\nTipo: {extension}")
        for year, documents in years.items():
            print(f"  Ano: {year}")
            for document in documents:
                print(f"    - {document.relative_path} ({document.size_bytes} bytes)")


def add_document(library: DigitalLibrary) -> None:
    """Coleta dados para adicionar um documento externo."""
    source_path = input("Caminho do documento de origem: ").strip()
    year = input("Ano de publicação: ").strip()
    new_name = input("Novo nome (opcional): ").strip() or None
    document = library.add_document(source_path, year, new_name)
    print(f"Documento adicionado: {document.relative_path}")


def create_document(library: DigitalLibrary) -> None:
    """Coleta dados para criar um documento textual."""
    title = input("Título do documento: ").strip()
    extension = input("Extensão (.txt, .md, .csv ou .json): ").strip()
    year = input("Ano de publicação: ").strip()
    print("Digite o conteúdo. Finalize com uma linha contendo apenas FIM.")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == "FIM":
            break
        lines.append(line)

    document = library.create_document(title, extension, year, "\n".join(lines))
    print(f"Documento criado: {document.relative_path}")


def read_document(library: DigitalLibrary) -> None:
    """Exibe o conteúdo ou resumo de um documento."""
    relative_path = input("Caminho relativo do documento: ").strip()
    print("\n----- CONTEÚDO/RESUMO -----")
    print(library.read_document(relative_path))


def open_document(library: DigitalLibrary) -> None:
    """Abre o documento selecionado no sistema operacional."""
    relative_path = input("Caminho relativo do documento: ").strip()
    path = library.open_document(relative_path)
    print(f"Documento aberto: {path}")


def rename_document(library: DigitalLibrary) -> None:
    """Coleta dados para renomear um documento."""
    relative_path = input("Caminho relativo atual: ").strip()
    new_name = input("Novo nome: ").strip()
    document = library.rename_document(relative_path, new_name)
    print(f"Documento renomeado para: {document.relative_path}")


def remove_document(library: DigitalLibrary) -> None:
    """Remove documento após confirmação do usuário."""
    relative_path = input("Caminho relativo do documento: ").strip()
    confirmation = input("Confirmar remoção? Digite SIM: ").strip().upper()
    if confirmation != "SIM":
        print("Remoção cancelada.")
        return
    library.remove_document(relative_path)
    print("Documento removido com sucesso.")


def create_directory(library: DigitalLibrary) -> None:
    """Coleta dados para criar um diretório."""
    relative_path = input("Caminho relativo do diretório: ").strip()
    path = library.create_directory(relative_path)
    print(f"Diretório criado/verificado: {Path(path).name}")


def show_directories(library: DigitalLibrary) -> None:
    """Exibe os diretórios internos da biblioteca."""
    directories = library.list_directories()
    if not directories:
        print("Nenhum diretório encontrado.")
        return

    print("Diretórios:")
    for directory in directories:
        print(f"- {directory}")


def remove_directory(library: DigitalLibrary) -> None:
    """Remove diretório após confirmação do usuário."""
    relative_path = input("Caminho relativo do diretório: ").strip()
    force_answer = input("Remover conteúdo interno também? (s/N): ").strip().lower()
    force = force_answer == "s"
    confirmation = input("Confirmar remoção? Digite SIM: ").strip().upper()
    if confirmation != "SIM":
        print("Remoção cancelada.")
        return
    library.remove_directory(relative_path, force=force)
    print("Diretório removido com sucesso.")
