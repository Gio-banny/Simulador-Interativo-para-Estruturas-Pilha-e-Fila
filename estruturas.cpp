#include <iostream>
#include <vector>
#include <stdexcept>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h> // Essencial para converter std::vector para list do Python automaticamente

using namespace std;
namespace py = pybind11;

// =========================================================
// Classe Nó (Base para Pilha e Fila)
// =========================================================
class No {
public:
    int info;
    No* lig;
    
    No(int valor, No* prox = nullptr) : info(valor), lig(prox) {}
};

// =========================================================
// Classe Pilha (LIFO - Last In, First Out)
// =========================================================
class Pilha {
private:
    No* topo;

public:
    // Construtor
    Pilha() : topo(nullptr) {}

    // Destrutor - libera memória
    ~Pilha() {
        while (!vazia()) {
            desempilha();
        }
    }

    // Verifica se a pilha está vazia
    bool vazia() const {
        return topo == nullptr;
    }

    // Insere no topo
    void empilha(int elemento) {
        topo = new No(elemento, topo);
    }

    // Remove e retorna do topo (Adaptado para Python)
    int desempilha() {
        if (vazia()) {
            throw std::runtime_error("Erro: Tentativa de desempilhar de uma pilha vazia!");
        }
        int elemento = topo->info;
        No* aux = topo;
        topo = topo->lig;
        delete aux;
        return elemento;
    }

    // Funcionalidades Extras
    int getTamanho() const {
        int count = 0;
        No* aux = topo;
        while (aux != nullptr) {
            count++;
            aux = aux->lig;
        }
        return count;
    }

    int getMaior() const {
        if (vazia()) throw std::runtime_error("Pilha vazia!");
        int maior = topo->info;
        No* aux = topo->lig;
        while (aux != nullptr) {
            if (aux->info > maior) maior = aux->info;
            aux = aux->lig;
        }
        return maior;
    }

    int getMenor() const {
        if (vazia()) throw std::runtime_error("Pilha vazia!");
        int menor = topo->info;
        No* aux = topo->lig;
        while (aux != nullptr) {
            if (aux->info < menor) menor = aux->info;
            aux = aux->lig;
        }
        return menor;
    }

    int getSoma() const {
        int soma = 0;
        No* aux = topo;
        while (aux != nullptr) {
            soma += aux->info;
            aux = aux->lig;
        }
        return soma;
    }

    // Retorna todos os itens para o Frontend (Streamlit) desenhar a estrutura
    std::vector<int> getItens() const {
        std::vector<int> itens;
        No* aux = topo;
        while (aux != nullptr) {
            itens.push_back(aux->info);
            aux = aux->lig;
        }
        return itens; // No Python, o topo será o índice 0 da lista
    }
};

// =========================================================
// Classe Fila (FIFO - First In, First Out)
// =========================================================
class Fila {
private:
    No* com;  // Início (começo) da fila
    No* fim;  // Fim da fila
    int nro;  // Quantidade de elementos

public:
    // Construtor
    Fila() : com(nullptr), fim(nullptr), nro(0) {}

    // Destrutor - libera memória
    ~Fila() {
        while (!vazia()) {
            retira();
        }
    }

    // Verifica se a fila está vazia
    bool vazia() const {
        return nro == 0;
    }

    // Insere no fim da fila
    void insere(int novo) {
        No* p = new No(novo);
        if (nro == 0) {
            com = fim = p;
        } else {
            fim->lig = p;
            fim = p;
        }
        nro++;
    }

    // Remove e retorna do início da fila (Adaptado para Python)
    int retira() {
        if (vazia()) {
            throw std::runtime_error("Erro: Tentativa de retirar de uma fila vazia!");
        }
        No* p = com;
        int valor = p->info;
        com = p->lig;
        nro--;
        if (nro == 0) {
            fim = nullptr;
        }
        delete p;
        return valor;
    }

    // Funcionalidades Extras 
    int getTamanho() const {
        return nro;
    }

    int getMaior() const {
        if (vazia()) throw std::runtime_error("Fila vazia!");
        int maior = com->info;
        No* aux = com->lig;
        while (aux != nullptr) {
            if (aux->info > maior) maior = aux->info;
            aux = aux->lig;
        }
        return maior;
    }

    int getMenor() const {
        if (vazia()) throw std::runtime_error("Fila vazia!");
        int menor = com->info;
        No* aux = com->lig;
        while (aux != nullptr) {
            if (aux->info < menor) menor = aux->info;
            aux = aux->lig;
        }
        return menor;
    }

    int getSoma() const {
        int soma = 0;
        No* aux = com;
        while (aux != nullptr) {
            soma += aux->info;
            aux = aux->lig;
        }
        return soma;
    }

    // Retorna todos os itens para o Frontend (Streamlit) desenhar a estrutura
    std::vector<int> getItens() const {
        std::vector<int> itens;
        No* aux = com;
        while (aux != nullptr) {
            itens.push_back(aux->info);
            aux = aux->lig;
        }
        return itens; // No Python, o começo da fila será o índice 0
    }
};

// =========================================================
// Módulo Pybind11 (Ponte de Integração C++ <-> Python)
// =========================================================
PYBIND11_MODULE(estruturas, m) {
    m.doc() = "Módulo de Estruturas de Dados implementado em C++ para PCO001";

    // Bindings para a classe Pilha
    py::class_<Pilha>(m, "Pilha")
        .def(py::init<>())
        .def("empilha", &Pilha::empilha)
        .def("desempilha", &Pilha::desempilha)
        .def("vazia", &Pilha::vazia)
        .def("getTamanho", &Pilha::getTamanho)
        .def("getMaior", &Pilha::getMaior)
        .def("getMenor", &Pilha::getMenor)
        .def("getSoma", &Pilha::getSoma)
        .def("getItens", &Pilha::getItens);

    // Bindings para a classe Fila
    py::class_<Fila>(m, "Fila")
        .def(py::init<>())
        .def("insere", &Fila::insere)
        .def("retira", &Fila::retira)
        .def("vazia", &Fila::vazia)
        .def("getTamanho", &Fila::getTamanho)
        .def("getMaior", &Fila::getMaior)
        .def("getMenor", &Fila::getMenor)
        .def("getSoma", &Fila::getSoma)
        .def("getItens", &Fila::getItens);
}