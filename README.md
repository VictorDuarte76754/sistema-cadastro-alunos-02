# Sistema de Cadastro de Alunos — Versão 2.0

**Python 3 · SQLite · SQL · CRUD**

Sistema de gerenciamento de alunos executado no terminal, desenvolvido como atividade acadêmica da disciplina de Coding.

---

## 1. Sobre o projeto

Este projeto foi desenvolvido para o curso de **Análise e Desenvolvimento de Sistemas (ADS)**, na disciplina de **Coding**, ministrada pela docente **Juliana Mafra**, no **Centro Universitário Maurício de Nassau (UNINASSAU)**, em Caruaru, Pernambuco.

A versão 2.0 dá continuidade à atividade anterior, substituindo o armazenamento em listas, dicionários e arquivos JSON por um banco de dados relacional SQLite. Todas as operações de cadastro, consulta, atualização e exclusão são realizadas diretamente no banco de dados, garantindo a persistência dos registros mesmo após o encerramento do programa.

## 2. Funcionalidades

| Opção | Funcionalidade | Operação SQL |
| :---: | :--- | :--- |
| 1 | Cadastrar aluno | `INSERT` |
| 2 | Listar todos os alunos | `SELECT` |
| 3 | Buscar aluno pelo nome | `SELECT` + `WHERE` |
| 4 | Atualizar dados de um aluno pelo ID | `UPDATE` |
| 5 | Remover aluno pelo ID | `DELETE` |
| 6 | Mostrar média geral das notas | `AVG()` |
| 7 | Sair ou reiniciar o sistema | — |

### Recursos adicionais

- Criação automática do banco de dados e da tabela de alunos;
- Validação de nomes, idades, notas e identificadores;
- Consultas parametrizadas para prevenir SQL Injection nas operações com entradas do usuário;
- Cancelamento de cadastro, busca, atualização e remoção;
- Atualização individual de informações, preservando os campos que não precisam ser alterados;
- Confirmação antes da exclusão de um registro;
- Aceitação de notas com vírgula ou ponto decimal;
- Reinicialização do sistema sem perda de dados.

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade |
| :--- | :--- |
| **Python 3** | Desenvolvimento da lógica e da interface no terminal |
| **SQLite** | Armazenamento persistente dos registros |
| **SQL** | Manipulação e consulta dos dados |
| **sqlite3** | Comunicação entre Python e SQLite |
| **pathlib** | Definição do caminho do banco de dados |
| **Visual Studio Code** | Ambiente de desenvolvimento |
| **Git e GitHub** | Versionamento e disponibilização do código-fonte |

## 4. Estrutura do banco de dados

O arquivo `alunos.db` é criado automaticamente na mesma pasta do código-fonte. Ele contém a tabela `alunos`, com a seguinte estrutura:

| Campo | Tipo | Restrições |
| :--- | :--- | :--- |
| `id` | `INTEGER` | Chave primária com incremento automático |
| `nome` | `TEXT` | Obrigatório e não vazio |
| `idade` | `INTEGER` | Obrigatória e maior que zero |
| `nota` | `REAL` | Obrigatória e entre 0 e 10 |

O armazenamento principal é realizado exclusivamente no banco de dados. Os registros não são mantidos em listas ou dicionários como mecanismo de armazenamento.

## 5. Como executar

### Pré-requisitos

- Python 3 instalado;
- Visual Studio Code ou outro editor de código (opcional).

As bibliotecas `sqlite3` e `pathlib` fazem parte da biblioteca padrão do Python. Não é necessário instalar dependências externas nem configurar um servidor de banco de dados.

### Execução

1. Baixe ou clone o repositório pelo GitHub.
2. Abra a pasta do projeto no VS Code.
3. Abra o terminal integrado.
4. Execute o comando:

```bash
python main.py
```

No Windows, caso o comando `python` não esteja disponível, também é possível utilizar o inicializador do Python, se instalado:

```bash
py main.py
```

O banco de dados será criado na primeira execução, caso ainda não exista. Os dados cadastrados continuarão disponíveis nas próximas execuções.

### Menu principal

```text
==============================
      SISTEMA DE ALUNOS
==============================
1. Cadastrar aluno
2. Listar todos os alunos
3. Buscar aluno pelo nome
4. Atualizar dados de um aluno
5. Remover aluno
6. Mostrar média geral das notas
7. Sair
==============================
```

Durante a atualização de um aluno, pressione `Enter` para manter o valor atual de um campo ou digite `cancelar` para cancelar a operação.

## 6. Evolução do projeto

| Versão | Características |
| :--- | :--- |
| **1.0** | Cadastro de alunos utilizando listas e dicionários em Python |
| **1.1** | Inclusão da edição de registros e da persistência em arquivos JSON |
| **2.0** | Migração do mecanismo de armazenamento para SQLite, operações CRUD em SQL, identificação por ID e cálculo da média com `AVG()` |

Os dados de eventuais arquivos JSON antigos não são importados automaticamente para o SQLite.

## 7. Integrantes

| Nome completo | Matrícula |
| :--- | :--- |
| José Victor Bezerra Quirino | 01927315 |
| Victor Emanuel de Morais Duarte | 01912375 |

## 8. Informações acadêmicas

| Informação | Descrição |
| :--- | :--- |
| **Instituição** | Centro Universitário Maurício de Nassau (UNINASSAU) |
| **Unidade** | Caruaru — PE |
| **Curso** | Análise e Desenvolvimento de Sistemas |
| **Disciplina** | Coding |
| **Docente** | Juliana Mafra |
| **Valor da atividade** | 3,0 pontos |
| **Data de entrega** | 28/11/2026 |

---

Projeto desenvolvido para fins acadêmicos — ADS, UNINASSAU Caruaru, 2026.
