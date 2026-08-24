# 💰 Meu Controle Financeiro

Um sistema de controle financeiro desenvolvido em **Python**, criado para praticar e aplicar conceitos fundamentais de programação em um projeto completo e funcional.

O sistema permite cadastrar, consultar, editar e excluir receitas e despesas, além de gerar resumos financeiros e realizar filtros por categoria e período.

---

## 📌 Sobre o projeto

O **Meu Controle Financeiro** nasceu como um projeto de prática durante meus estudos de Python.

A ideia inicial era criar um programa simples para registrar receitas e despesas. Ao longo do desenvolvimento, o projeto foi evoluindo e passou a contar com:

* Sistema de cadastro de movimentações
* Validação de dados
* Tratamento de erros
* Organização através de funções
* Persistência de dados em arquivo JSON
* Controle de datas
* Filtros
* Edição e exclusão de registros
* Resumos e cálculos financeiros

O projeto foi desenvolvido com foco em **aprendizado prático**, transformando conceitos estudados em um sistema real de linha de comando.

---

## ✨ Funcionalidades

### 💵 Receitas

* Adicionar receitas
* Informar valor, descrição e categoria
* Registrar automaticamente a data
* Visualizar receitas cadastradas
* Editar receitas
* Excluir receitas

### 💸 Despesas

* Adicionar despesas
* Informar valor, descrição e categoria
* Registrar automaticamente a data
* Visualizar despesas cadastradas
* Editar despesas
* Excluir despesas

### 📊 Resumo financeiro

O sistema apresenta informações como:

* Total de receitas
* Total de despesas
* Saldo atual
* Quantidade de receitas
* Quantidade de despesas
* Maior despesa
* Percentual das receitas utilizado pelas despesas

### 🔎 Filtros

É possível filtrar as despesas por:

* Categoria
* Período de datas

O filtro por período também apresenta os totais de receitas, despesas e o saldo correspondente ao período selecionado.

### 🛡️ Validação e tratamento de erros

O sistema possui validações para evitar entradas incorretas, incluindo:

* Valores menores ou iguais a zero
* Campos de texto vazios
* Opções de menu inválidas
* Valores que não são números
* Índices de movimentações inexistentes
* Arquivos JSON inválidos ou inexistentes

---

## 🛠️ Tecnologias utilizadas

* **Python**
* **JSON**
* **datetime**

O projeto utiliza apenas recursos da biblioteca padrão do Python, não sendo necessárias bibliotecas externas para executá-lo.

---

## 🧠 Conceitos de programação utilizados

Durante o desenvolvimento foram aplicados diversos conceitos de Python:

* Variáveis
* Tipos de dados
* Listas
* Dicionários
* Estruturas condicionais
* `for` e `while`
* `enumerate()`
* `len()`
* `append()`
* `pop()`
* `max()`
* Funções
* Parâmetros
* `return`
* `try/except`
* Tratamento de exceções
* Manipulação de arquivos
* JSON
* `datetime`
* `strftime()`
* `strptime()`
* Listas e estruturas de dados
* CRUD
* Persistência de dados

---

## 🔄 CRUD

O projeto implementa as quatro operações básicas de um sistema de gerenciamento de dados:

| Operação   | Implementação                 |
| ---------- | ----------------------------- |
| **Create** | Adicionar receitas e despesas |
| **Read**   | Visualizar movimentações      |
| **Update** | Editar movimentações          |
| **Delete** | Excluir movimentações         |

---

## 🖥️ Exemplo de utilização

Ao iniciar o programa, o usuário encontra o menu principal:

```text
==================================================
              💰 MEU CONTROLE FINANCEIRO
==================================================

1 - 💵 Adicionar receita
2 - 💸 Adicionar despesa
3 - 📋 Ver movimentações
4 - 📊 Resumo financeiro
5 - 🔎 Filtrar por categoria
6 - 📅 Filtrar por período
7 - ✏️  Editar movimentação
8 - 🗑️  Excluir movimentação
9 - 🚪 Sair

==================================================
```

### 📊 Exemplo de resumo

```text
-------------------------
MEU RESUMO FINANCEIRO
-------------------------

Total de Receitas: R$ 2.500,00
Total de Despesas: R$ 850,00
Saldo Atual: R$ 1.650,00

Quantidade de Receitas: 3
Quantidade de Despesas: 8

Maior despesa: Mercado - R$ 350,00

Percentual das receitas gasto: 34.00%
```

### 📅 Exemplo de filtro por período

```text
-------------------------
FILTRAR POR DATA
-------------------------

Digite a data inicial (DD/MM/AAAA): 01/08/2026
Digite a data final (DD/MM/AAAA): 31/08/2026
```

O sistema então apresenta somente as movimentações encontradas dentro do período informado e calcula os respectivos totais.

---

## 💾 Persistência dos dados

Os dados são armazenados em um arquivo `JSON`.

Isso permite que as informações continuem disponíveis mesmo depois que o programa seja encerrado.

Exemplo de estrutura:

```json
{
    "receitas": [
        {
            "valor": 2500,
            "descrição": "Salário",
            "categoria": "Trabalho",
            "data": "01/08/2026"
        }
    ],
    "despesas": [
        {
            "valor": 350,
            "descrição": "Mercado",
            "categoria": "Alimentação",
            "data": "05/08/2026"
        }
    ]
}
```

---

## 📂 Estrutura do projeto

```text
controle-financeiro/
│
├── controle_financeiro.py
├── dados_exemplo.json
├── README.md
├── .gitignore
└── requirements.txt
```

### Arquivos

**`controle_financeiro.py`**
Código principal do sistema.

**`dados_exemplo.json`**
Arquivo com dados fictícios utilizados para demonstrar o funcionamento do sistema.

**`README.md`**
Documentação do projeto.

**`.gitignore`**
Define arquivos que não devem ser enviados ao repositório.

**`requirements.txt`**
Informa as dependências do projeto.

---

## 📚 O que aprendi desenvolvendo este projeto

Este projeto foi uma oportunidade para transformar conteúdos estudados em Python em uma aplicação funcional.

Durante o desenvolvimento, aprendi principalmente a:

* Estruturar um programa utilizando funções;
* Trabalhar com listas de dicionários;
* Criar menus interativos;
* Validar informações fornecidas pelo usuário;
* Utilizar `try/except` para tratar erros;
* Trabalhar com arquivos externos;
* Salvar e carregar informações utilizando JSON;
* Trabalhar com datas utilizando `datetime`;
* Criar filtros por categoria e período;
* Manipular elementos de listas;
* Implementar operações de CRUD;
* Pensar em situações que poderiam fazer o programa quebrar;
* Organizar melhor o código;
* Transformar um exercício simples em um projeto completo.

Uma das partes mais importantes do desenvolvimento foi perceber que programar não é apenas fazer o código funcionar, mas também **prever erros, organizar o código e pensar na experiência de quem vai utilizar o programa**.

---

## 🚀 Possíveis melhorias futuras

Este projeto pode continuar evoluindo. Algumas ideias para futuras versões:

* Interface gráfica;
* Gráficos financeiros;
* Metas de economia;
* Categorias personalizadas;
* Relatórios mensais;
* Exportação para Excel ou CSV;
* Sistema de login;
* Banco de dados;
* API;
* Aplicativo mobile.

---

## 👨‍💻 Autor

**Estevão Evangelista Fernandes**

Projeto desenvolvido como parte do meu processo de aprendizado em **Python e programação**.

---

## ⭐ Considerações finais

O **Meu Controle Financeiro** representa uma evolução do meu aprendizado em Python: começou com conceitos básicos e foi crescendo conforme novos conhecimentos foram sendo aplicados ao projeto.

Mais do que um sistema financeiro, este projeto representa minha prática com **lógica de programação, organização de código, tratamento de erros, manipulação de dados e desenvolvimento de aplicações funcionais**.
