import streamlit as st
import estruturas

# 10. Definição de Paleta de Cores Padrão via CSS
STYLING_CSS = """
<style>
    /* Estilização geral dos cards e contêineres */
    .op-card {
        background-color: #1F2937;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #4B5563;
        margin-bottom: 20px;
    }
    .historico-box {
        background-color: #111827;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #374151;
        max-height: 250px;
        overflow-y: auto;
        font-family: monospace;
    }
    /* 9. ANIMAÇÕES CSS E CORES (Azul=Estrutura, Verde=Inserção, Vermelho=Remoção) */
    .node-block {
        background-color: #2563EB; /* Azul Padrão Estrutura */
        color: white;
        padding: 12px;
        border-radius: 6px;
        text-align: center;
        font-weight: bold;
        border: 2px solid #1D4ED8;
        margin: 4px auto;
        width: 140px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease-in-out;
    }
    .node-block:hover {
        transform: scale(1.08);
        box-shadow: 0 10px 15px rgba(37,99,235,0.4);
    }
    .node-topo { background-color: #DC2626 !important; border-color: #B91C1C !important; } /* Vermelho Remoção/Topo */
    .node-inicio { background-color: #16A34A !important; border-color: #15803D !important; } /* Verde Inserção/Início */
    .node-fim { background-color: #EA580C !important; border-color: #C2410C !important; } /* Laranja Fim */
    .node-inicio-fim { background-color: #2563EB !important; border-color: #1D4ED8 !important; }

    /* Setas e Indicadores de Ponteiros */
    .seta-v { text-align: center; color: #9CA3AF; font-size: 20px; margin: 2px 0; }
    .seta-h { display: inline-block; color: #9CA3AF; font-size: 20px; margin: 0 8px; vertical-align: middle; }
    .null-pointer { font-family: monospace; color: #EF4444; font-weight: bold; text-align: center; }
</style>"""

st.set_page_config(page_title="Estruturas de Dados PCO001", layout="wide")
st.markdown(STYLING_CSS, unsafe_allow_html=True)

# Inicialização de Estados Persistentes (4. Última Operação e 5. Histórico)
if "pilha" not in st.session_state:
    st.session_state.pilha = estruturas.Pilha()
if "fila" not in st.session_state:
    st.session_state.fila = estruturas.Fila()
if "ultima_operacao" not in st.session_state:
    st.session_state.ultima_operacao = "Nenhuma operação realizada ainda."
if "historico" not in st.session_state:
    st.session_state.historico = []
if "cpp_code" not in st.session_state:
    st.session_state.cpp_code = "// Aguardando chamadas do Frontend..."

# ==========================================
# 1. TRANSFORMAR A SIDEBAR EM PAINEL DE CONTROLE
# ==========================================
st.sidebar.markdown("# ⚙️ CONFIGURAÇÕES")
estrutura_selecionada = st.sidebar.radio(
    "Selecione a Estrutura Ativa:",
    ["Pilha (LIFO)", "Fila (FIFO)"]
)

st.sidebar.divider()
st.sidebar.markdown("### 🛠️ Operações")
valor_input = st.sidebar.number_input("Valor Numérico do Nó:", value=0, step=1)

# Lógica de Captura e Processamento Baseada na Escolha
is_pilha = (estrutura_selecionada == "Pilha (LIFO)")
estrutura_atual = st.session_state.pilha if is_pilha else st.session_state.fila
col_in, col_rem = st.sidebar.columns(2)

# Clique em Inserir (Empilhar / Inserir Fila)
if col_in.button("📥 Inserir", use_container_width=True):
    if is_pilha:
        st.session_state.pilha.empilha(valor_input)
        st.session_state.ultima_operacao = f"✓ Inserido na Pilha: {valor_input}"
        st.session_state.historico.append(f"Push({valor_input})")
        st.session_state.cpp_code = f"Pilha::empilha({valor_input});"
    else:
        st.session_state.fila.insere(valor_input)
        st.session_state.ultima_operacao = f"✓ Inserido na Fila: {valor_input}"
        st.session_state.historico.append(f"Insere({valor_input})")
        st.session_state.cpp_code = f"Fila::insere({valor_input});"
    st.rerun()

# Clique em Remover (Desempilhar / Retirar Fila)
if col_rem.button("📤 Remover", use_container_width=True):
    try:
        if is_pilha:
            val = st.session_state.pilha.desempilha()
            st.session_state.ultima_operacao = f"✓ Removido da Pilha: {val}"
            st.session_state.historico.append(f"Pop() -> {val}")
            st.session_state.cpp_code = "Pilha::desempilha();"
        else:
            val = st.session_state.fila.retira()
            st.session_state.ultima_operacao = f"✓ Removido da Fila: {val}"
            st.session_state.historico.append(f"Retira() -> {val}")
            st.session_state.cpp_code = "Fila::retira();"
        st.rerun()
    except Exception:
        st.sidebar.error("❌ Erro: Estrutura já está vazia!")

st.sidebar.divider()
st.sidebar.markdown("### 📋 Legenda de Destaques")
st.sidebar.markdown("<span style='color:#DC2626; font-weight:bold;'>■</span> 🔴 Topo (Pilha)", unsafe_allow_html=True)
st.sidebar.markdown("<span style='color:#16A34A; font-weight:bold;'>■</span> 🟢 Início / Head (Fila)", unsafe_allow_html=True)
st.sidebar.markdown("<span style='color:#EA580C; font-weight:bold;'>■</span> 🟠 Fim / Tail (Fila)", unsafe_allow_html=True)
st.sidebar.markdown("<span style='color:#2563EB; font-weight:bold;'>■</span> 🔵 Nós Internos / Conexões", unsafe_allow_html=True)

# ==========================================
# CORPO PRINCIPAL DO DASHBOARD
# ==========================================
st.title(f"🖥️ Dashboard de Controle: {estrutura_selecionada.upper()}")

# Captura de Métricas em Tempo Real do C++
vazia = estrutura_atual.vazia()
tamanho = estrutura_atual.getTamanho()
soma = 0 if vazia else estrutura_atual.getSoma()
maior = 0 if vazia else estrutura_atual.getMaior()
menor = 0 if vazia else estrutura_atual.getMenor()
itens = estrutura_atual.getItens()

# 2. UM DASHBOARD VERDADEIRO (Métricas posicionadas no topo da tela)
m1, m2, m3, m4 = st.columns(4)
m1.metric(label="🔢 Tamanho da Estrutura", value=tamanho)
m2.metric(label="➕ Soma dos Elementos", value=soma)
m3.metric(label="🔺 Maior Valor", value="N/A" if vazia else maior)
m4.metric(label="🔻 Menor Valor", value="N/A" if vazia else menor)

st.divider()

# Layout em Duas Colunas: Visualização à Esquerda, Logs/Histórico à Direita
col_visualizacao, col_logs = st.columns([2, 1])

with col_visualizacao:
    st.markdown("### Representação Visual da Memória Dinâmica")
    
    if vazia:
        st.info("A estrutura de dados está atualmente vazia na memória do C++. Insira valores na barra lateral.")
    else:
        if is_pilha:
            # 7. DIREÇÃO DAS OPERAÇÕES (Pilha - Indicação Push/Pop)
            st.markdown("<div style='text-align:center; color:#16A34A; font-weight:bold;'> Entrada (Push) [ ↓ ]</div>", unsafe_allow_html=True)
            st.markdown("<div class='seta-v'>▼</div>", unsafe_allow_html=True)
            
            # 6. MELHORAR BASTANTE A REPRESENTAÇÃO / 11. MOSTRAR PONTEIROS
            st.markdown("<div style='text-align:center; font-size:12px; font-weight:bold; color:#DC2626;'> TOPO (Ponteiro Principal)</div>", unsafe_allow_html=True)
            st.markdown("<div class='seta-v'>▼</div>", unsafe_allow_html=True)
            
            for idx, valor in enumerate(itens):
                classe_css = "node-block node-topo" if idx == 0 else "node-block"
                st.markdown(f"<div class='{classe_css}'>{valor}</div>", unsafe_allow_html=True)
                
                # Exibe o ponteiro 'lig' apontando para o próximo nó abaixo
                st.markdown("<div class='seta-v'>│ <span style='font-size:10px; color:#9CA3AF;'>lig</span></div>", unsafe_allow_html=True)
                st.markdown("<div class='seta-v'>▼</div>", unsafe_allow_html=True)
                
            st.markdown("<div class='null-pointer'>nullptr</div>", unsafe_allow_html=True)
            st.markdown("<div class='seta-v'>▲</div>", unsafe_allow_html=True)
            st.markdown("<div style='text-align:center; color:#DC2626; font-weight:bold;'> Saída (Pop) [ ↑ ]</div>", unsafe_allow_html=True)
            
        else:
            # 8. FAZER A FILA PARECER UMA FILA DE VERDADE / 11. MOSTRAR PONTEIROS
            st.markdown("<div style='color:#DC2626; font-weight:bold; margin-bottom:10px;'> Saída (Retira) [ ← ]</div>", unsafe_allow_html=True)
            
            # Montagem da estrutura de Fila Horizontal combinando HTML inline
            html_fila = "<div style='white-space: nowrap; overflow-x: auto; padding: 20px 0;'>"
            html_fila += "<span style='color:#16A34A; font-weight:bold; font-size:12px; vertical-align:middle;'>🟢 COM (Head) ➜ </span>"
            
            for idx, valor in enumerate(itens):
                # Define cor baseada na posição (Início, Fim, ou Único)
                if len(itens) == 1:
                    cor_classe = "node-block node-inicio-fim"
                elif idx == 0:
                    cor_classe = "node-block node-inicio"
                elif idx == len(itens) - 1:
                    cor_classe = "node-block node-fim"
                else:
                    cor_classe = "node-block"
                    
                # Incorpora o bloco inline na fila
                html_fila += f"<div class='{cor_classe}' style='display:inline-block; vertical-align:middle; margin:0;'>{valor}</div>"
                
                # Seta representando o ponteiro 'lig' para o próximo elemento à direita
                html_fila += "<span class='seta-h'>──<span style='font-size:9px;color:#9CA3AF;vertical-align:super;'>lig</span>➔</span>"
                
            html_fila += "<span class='null-pointer' style='vertical-align:middle;'>nullptr</span>"
            html_fila += "<span style='color:#EA580C; font-weight:bold; font-size:12px; vertical-align:middle;'> ➜ FIM (Tail)</span>"
            html_fila += "</div>"
            
            st.markdown(html_fila, unsafe_allow_html=True)
            st.markdown("Entrada (Insere) [ ← ]", unsafe_allow_html=True)

with col_logs:
    # 3. ÁREA DE OPERAÇÕES SEPARADA (Card de Monitoramento da última ação)
    st.markdown("### Monitoramento")
    st.markdown(
        f"<div class='op-card'>"
        f"📋 Última Operação Realizada:<br>"
        f"<strong>{st.session_state.ultima_operacao}</strong>"
        f"</div>",
        unsafe_allow_html=True
    )
    # 12. EXIBIR O CÓDIGO EXECUTADO (Garante o mapeamento C++)
    st.markdown("💻 Código Backend Chamado (C++):")
    st.code(st.session_state.cpp_code, language="cpp")
    
    # 5. HISTÓRICO DAS OPERAÇÕES
    st.markdown("📜 Histórico Completo da Sessão:")
    if not st.session_state.historico:
        st.caption("Nenhuma ação registrada.")
    else:
        hist_html = "<div class='historico-box'>"
        for acao in reversed(st.session_state.historico):
            hist_html += f" {acao}<br>"
        hist_html += "</div>"
        st.markdown(hist_html, unsafe_allow_html=True)

st.divider()

## ==========================================
## 13. PAINEL DE ARQUITETURA DO PROJETO
## ==========================================
st.markdown("### Arquitetura de Integração do Projeto")
st.code("""
┌────────────────────────────────────────────────────────┐
│ CAMADA DE INTERFACE                                    │
│ Streamlit Framework (Python)                           │
└───────────────────────────┬────────────────────────────┘
                            │
                            ▼ [ Chamadas de Métodos ]
┌────────────────────────────────────────────────────────┐
│ VINCULAÇÃO E TRADUÇÃO DE TIPOS                         │
│ Pybind11 Bridge Module                                 │
└───────────────────────────┬────────────────────────────┘
                            │
                            ▼ [ Manipulação em Memória Dinâmica ]
┌────────────────────────────────────────────────────────┐
│ LÓGICA E ESTRUTURA DE DADOS                            │
│ Classes C++ Puras (Alocação com Ponteiros)             │
└────────────────────────────────────────────────────────┘
""", language="text")
