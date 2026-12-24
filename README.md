# 🚚 Sertão Express

Projeto acadêmico desenvolvido em Python para a disciplina de Algoritmos e Estruturas de Dados (AED), com o objetivo de representar uma rede de distribuição de encomendas utilizando **grafos**.

O sistema simula uma rede de localidades conectadas por ruas e utiliza algoritmos de busca para explorar a rede e encontrar rotas alternativas quando uma conexão é bloqueada.

## 🎯 Objetivo

Demonstrar, na prática, a aplicação de grafos e algoritmos de busca em um cenário de distribuição de encomendas, simulando situações em que determinadas ruas podem ficar indisponíveis.

## ⚙️ Funcionalidades

- **Cadastro de vértices:** adiciona localidades à rede de distribuição.
- **Cadastro de arestas:** estabelece conexões entre as localidades.
- **BFS (Busca em Largura):** encontra a menor rota entre dois locais, considerando a quantidade de conexões.
- **DFS (Busca em Profundidade):** explora a rede por meio de chamadas recursivas.
- **Bloqueio de ruas:** remove uma conexão entre duas localidades, simulando a interdição de uma rua.
- **Busca por rota alternativa:** executa novamente o BFS para encontrar outro caminho após o bloqueio.

## 🧠 Conceitos e estruturas utilizados

O projeto aplica os seguintes conceitos:

- **Grafos não direcionados:** representam as localidades e suas conexões.
- **Lista de adjacência:** estrutura utilizada para armazenar os vértices e seus vizinhos.
- **Fila:** estrutura implementada manualmente para auxiliar na execução do BFS.
- **Recursividade:** utilizada na implementação do DFS.
- **Lista de visitados:** evita que os algoritmos processem repetidamente os mesmos vértices.

## 🗂️ Estrutura do projeto

```text
sertao-express/
│
├── main.py
├── atividadegrafo.py
├── fila.py
└── .gitignore
```

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Inicializa o grafo e executa as operações do projeto. |
| `atividadegrafo.py` | Contém a classe `Grafo` e os algoritmos BFS e DFS. |
| `fila.py` | Implementa a estrutura de dados Fila utilizada pelo BFS. |
| `.gitignore` | Define os arquivos e diretórios ignorados pelo Git. |

## ▶️ Como executar

**1.** Clone o repositório:

```bash
git clone https://github.com/joaovictorcdl/sertao-express-python.git
```

**2.** Entre na pasta do projeto:

```bash
cd sertao-express-python
```

**3.** Execute o programa:

```bash
python main.py
```

Não são necessárias bibliotecas externas para executar o projeto.

## 📊 Demonstração dos algoritmos

### BFS — Antes do bloqueio

O algoritmo encontra a seguinte rota entre a Central de Distribuição (CD) e o Hospital (H):

```text
CD → C → H
```

**Total: 2 conexões.**

### Bloqueio de rua

O programa simula o bloqueio da conexão entre C e H, removendo essa aresta do grafo.

### BFS — Depois do bloqueio

Após a interdição, o algoritmo encontra uma rota alternativa:

```text
CD → A → F → H
```

**Total: 3 conexões.**

### DFS — Exploração da rede

O DFS percorre os vértices alcançáveis a partir da origem, explorando os caminhos em profundidade. A saída permite acompanhar as visitas, os avanços e os retornos das chamadas recursivas.

## 🛠️ Tecnologias utilizadas

- Python
- Git
- GitHub
