# Simulador Interativo de Estruturas de Dados 🧊

Este projeto é uma das avaliações da disciplina **PCO001 - Algoritmos e Estruturas de Dados**. 
Trata-se de uma aplicação web interativa que simula visualmente o comportamento e o gerenciamento de memória de **Pilhas (LIFO)** e **Filas (FIFO)**. 

A arquitetura do projeto foi dividida em duas camadas principais:
* **Backend (Lógica):** Implementado em **C++** utilizando alocação dinâmica de memória (ponteiros) para construir as estruturas de Nós, Pilhas e Filas.
* **Frontend (Interface):** Construído em **Python** utilizando o framework **Streamlit** para uma visualização interativa.
* **Integração:** A comunicação entre C++ e Python foi realizada através de bindings gerados pela biblioteca **Pybind11**.

---

## Pré-requisitos e Dependências

Para compilar e executar este projeto, você precisará ter instalado em sua máquina (preferencialmente ambiente Linux, Mac ou WSL no Windows):

1. **Compilador C++** (GCC ou Clang) com suporte a C++17.
2. **Python 3.x** e o gerenciador de pacotes `pip`.
3. **Pybind11** (Para compilar o módulo C++ nativamente para Python).
4. **Streamlit** (Para rodar o servidor da interface web).

### Instalação das Dependências Python
Abra o seu terminal e execute o seguinte comando para instalar o Pybind11 e o Streamlit:
```bash
pip install pybind11 streamlit
```

---

## Como Compilar o Backend (C++)

Antes de rodar a interface, é obrigatório compilar o código-fonte C++ (`estruturas.cpp`) para gerar o módulo binário que o Python irá importar. 

No terminal, navegue até a pasta raiz do projeto e execute o comando abaixo:

```bash
g++ -O3 -Wall -shared -std=c++17 -fPIC $(python3 -m pybind11 --includes) estruturas.cpp -o estruturas$(python3-config --extension-suffix)
```
*Obs: Este comando irá gerar um arquivo compilado (como `estruturas.so` no Linux/Mac ou `estruturas.pyd` no Windows) no mesmo diretório.*

---

## Como Executar o Projeto (Frontend)

Com o módulo C++ devidamente compilado, agora você pode iniciar a aplicação web. No terminal, certifique-se de estar na pasta do projeto e execute:

```bash
streamlit run app.py
```

O servidor local será iniciado e a aplicação abrirá automaticamente no seu navegador padrão.
> **Nota para usuários de WSL (Windows):** Se o terminal exibir uma mensagem de erro indicando que não foi possível abrir o navegador automaticamente (ex: `Operation not supported`), inicie a aplicação em modo headless com o comando:
> `streamlit run app.py --server.headless true`
> E em seguida, acesse manualmente no seu navegador o endereço: **http://localhost:8501**

---

## Funcionalidades Implementadas
Na barra lateral esquerda da aplicação, você poderá escolher qual estrutura de dados deseja simular. As seguintes operações estão disponíveis para ambas (Pilha e Fila):
* **Inserção (Push/Insere):** Adiciona nós dinamicamente visualizando sua posição (Topo ou Fim).
* **Remoção (Pop/Retira):** Remove os nós respeitando a regra da estrutura.
* **Métricas em Tempo Real:** O painel estatístico consulta o backend em C++ a cada ação para retornar:
  * Tamanho atual da estrutura.
  * O Somatório de todos os valores.
  * O Maior elemento presente na estrutura.
  * O Menor elemento presente na estrutura.

---

**Desenvolvido para a a tividade extra de PCO001 - 2026.**