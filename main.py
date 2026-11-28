import sqlite3
from pathlib import Path


# O banco fica na mesma pasta do arquivo main.py.
BANCO = Path(__file__).resolve().parent / "alunos.db"


def criar_tabela(conexao):
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL CHECK (length(trim(nome)) > 0),
            idade INTEGER NOT NULL CHECK (idade > 0),
            nota REAL NOT NULL CHECK (nota BETWEEN 0 AND 10)
        )
    """)
    conexao.commit()


# Funções de validação. None significa que o usuário cancelou.
def ler_nome(atual=None):
    while True:
        nome = input("Digite o nome do aluno: ").strip()
        if nome.lower() == "cancelar":
            return None
        if nome:
            return nome
        if atual is not None:
            return atual
        print("O nome não pode ficar vazio.")


def ler_idade(atual=None):
    while True:
        entrada = input("Digite a idade do aluno: ").strip()
        if entrada.lower() == "cancelar":
            return None
        if entrada == "" and atual is not None:
            return atual
        try:
            idade = int(entrada)
            if idade > 0:
                return idade
        except ValueError:
            pass
        print("Digite uma idade inteira maior que 0.")


def ler_nota(atual=None):
    while True:
        entrada = input("Digite a nota do aluno (0 a 10): ").strip()
        if entrada.lower() == "cancelar":
            return None
        if entrada == "" and atual is not None:
            return atual
        try:
            nota = float(entrada.replace(",", "."))
            if 0 <= nota <= 10:
                return nota
        except ValueError:
            pass
        print("Digite uma nota válida entre 0 e 10.")


def ler_id():
    while True:
        entrada = input("Digite o ID do aluno ou 'cancelar': ").strip()
        if entrada.lower() == "cancelar":
            return None
        try:
            id_aluno = int(entrada)
            if id_aluno > 0:
                return id_aluno
        except ValueError:
            pass
        print("Digite um ID inteiro maior que 0.")


def exibir_aluno(aluno):
    id_aluno, nome, idade, nota = aluno
    print(f"ID: {id_aluno} | Nome: {nome} | Idade: {idade} | Nota: {nota:.2f}")


def cadastrar_aluno(conexao):
    print("\n--- CADASTRAR ALUNO ---")
    print("Digite 'cancelar' a qualquer momento para voltar ao menu.")

    nome = ler_nome()
    if nome is None:
        print("Cadastro cancelado.")
        return
    idade = ler_idade()
    if idade is None:
        print("Cadastro cancelado.")
        return
    nota = ler_nota()
    if nota is None:
        print("Cadastro cancelado.")
        return

    conexao.execute(
        "INSERT INTO alunos (nome, idade, nota) VALUES (?, ?, ?)",
        (nome, idade, nota)
    )
    conexao.commit()
    print(f"\nAluno {nome} cadastrado com sucesso!")


def listar_alunos(conexao):
    print("\n--- LISTA DE ALUNOS ---")
    registros = conexao.execute(
        "SELECT id, nome, idade, nota FROM alunos ORDER BY id"
    )
    encontrou = False
    for aluno in registros:
        exibir_aluno(aluno)
        encontrou = True
    if not encontrou:
        print("Nenhum aluno cadastrado.")


def buscar_aluno(conexao):
    print("\n--- BUSCAR ALUNO ---")
    print("Digite 'cancelar' para voltar ao menu.")
    nome = ler_nome()
    if nome is None:
        print("Busca cancelada.")
        return

    registros = conexao.execute(
        "SELECT id, nome, idade, nota FROM alunos WHERE nome = ? COLLATE NOCASE ORDER BY id",
        (nome,)
    )
    encontrou = False
    for aluno in registros:
        exibir_aluno(aluno)
        encontrou = True
    if not encontrou:
        print("Aluno não encontrado.")


def atualizar_aluno(conexao):
    print("\n--- ATUALIZAR ALUNO ---")
    listar_alunos(conexao)
    id_aluno = ler_id()
    if id_aluno is None:
        print("Atualização cancelada.")
        return

    aluno = conexao.execute(
        "SELECT id, nome, idade, nota FROM alunos WHERE id = ?",
        (id_aluno,)
    ).fetchone()
    if aluno is None:
        print("Aluno não encontrado.")
        return

    print("\nDados atuais:")
    exibir_aluno(aluno)
    print("Pressione Enter para manter o valor atual ou digite 'cancelar'.")

    nome = ler_nome(aluno[1])
    if nome is None:
        print("Atualização cancelada.")
        return
    idade = ler_idade(aluno[2])
    if idade is None:
        print("Atualização cancelada.")
        return
    nota = ler_nota(aluno[3])
    if nota is None:
        print("Atualização cancelada.")
        return

    conexao.execute(
        "UPDATE alunos SET nome = ?, idade = ?, nota = ? WHERE id = ?",
        (nome, idade, nota, id_aluno)
    )
    conexao.commit()
    print("\nDados atualizados com sucesso!")


def remover_aluno(conexao):
    print("\n--- REMOVER ALUNO ---")
    listar_alunos(conexao)
    id_aluno = ler_id()
    if id_aluno is None:
        print("Remoção cancelada.")
        return

    aluno = conexao.execute(
        "SELECT id, nome, idade, nota FROM alunos WHERE id = ?",
        (id_aluno,)
    ).fetchone()
    if aluno is None:
        print("Aluno não encontrado.")
        return

    exibir_aluno(aluno)
    confirmacao = input("Confirma a remoção? (s/n): ").strip().lower()
    if confirmacao != "s":
        print("Remoção cancelada.")
        return

    conexao.execute("DELETE FROM alunos WHERE id = ?", (id_aluno,))
    conexao.commit()
    print(f"Aluno {aluno[1]} removido com sucesso!")


def mostrar_media(conexao):
    print("\n--- MÉDIA GERAL ---")
    media = conexao.execute("SELECT AVG(nota) FROM alunos").fetchone()[0]
    if media is None:
        print("Não há alunos cadastrados para calcular a média.")
    else:
        print(f"Média geral das notas: {media:.2f}")


def mostrar_menu():
    print("\n==============================")
    print("      SISTEMA DE ALUNOS")
    print("==============================")
    print("1. Cadastrar aluno")
    print("2. Listar todos os alunos")
    print("3. Buscar aluno pelo nome")
    print("4. Atualizar dados de um aluno")
    print("5. Remover aluno")
    print("6. Mostrar média geral das notas")
    print("7. Sair")
    print("==============================")


def executar_sistema(conexao):
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_aluno(conexao)
        elif opcao == "2":
            listar_alunos(conexao)
        elif opcao == "3":
            buscar_aluno(conexao)
        elif opcao == "4":
            atualizar_aluno(conexao)
        elif opcao == "5":
            remover_aluno(conexao)
        elif opcao == "6":
            mostrar_media(conexao)
        elif opcao == "7":
            print("\nSessão encerrada.")
            while True:
                print("\n1. Reiniciar sistema")
                print("2. Fechar programa")
                escolha = input("Escolha uma opção: ").strip()
                if escolha == "1":
                    print("\nReiniciando sistema...")
                    break
                elif escolha == "2":
                    print("\nPrograma finalizado.")
                    return
                else:
                    print("Opção inválida. Escolha 1 ou 2.")
        else:
            print("Opção inválida. Escolha uma opção de 1 a 7.")


def main():
    conexao = sqlite3.connect(BANCO)
    try:
        criar_tabela(conexao)
        executar_sistema(conexao)
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
