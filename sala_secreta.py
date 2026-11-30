import streamlit as st
import time

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================
st.set_page_config(page_title="O Mistério da Sala Secreta", page_icon="🔍", layout="centered")

# ==========================================
# ESTILIZAÇÃO (CSS) - Visual Escuro
# ==========================================
st.markdown("""
<style>
    .stApp {
        background-color: #1a1410;
        color: #e8dcc4;
    }
    h1, h2, h3 {
        color: #d4af37 !important;
        font-family: 'Georgia', serif;
    }
    .stButton>button {
        background-color: #2b2118;
        color: #d4af37;
        border: 1px solid #d4af37;
        border-radius: 5px;
        transition: 0.3s;
        width: 100%;
    }
    .stButton>button:hover {
        background-color: #d4af37;
        color: #1a1410;
    }
    .stTextInput>div>div>input {
        background-color: #0d0a07;
        color: #e8dcc4;
        border: 1px solid #d4af37;
    }
    .log-box {
        background-color: #0d0a07;
        padding: 15px;
        border-left: 5px solid #d4af37;
        border-radius: 5px;
        font-family: monospace;
        margin-bottom: 15px;
        max-height: 200px;
        overflow-y: auto;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# GERENCIAMENTO DE ESTADO (SESSION STATE)
# ==========================================
if 'init' not in st.session_state:
    st.session_state.init = True
    st.session_state.tempo_restante = 600
    st.session_state.pontuacao = 0
    st.session_state.chave = False
    st.session_state.enigma = False
    st.session_state.cofre = False
    st.session_state.bilhete = False
    st.session_state.saida = False
    st.session_state.pistas = {"2": False, "5": False, "8": False, "1": False}
    st.session_state.inventario = []
    st.session_state.logs = ["Você acorda em uma sala antiga. A porta está trancada... Clique em INICIAR!"]
    st.session_state.iniciado = False
    st.session_state.tempo_inicio = 0
    st.session_state.fim_jogo = False
    st.session_state.vitoria = False

def log(mensagem):
    # Adiciona a mensagem no topo da lista de logs
    st.session_state.logs.insert(0, mensagem)

def add_pontos(pontos):
    st.session_state.pontuacao += pontos

def add_inventario(item):
    if item not in st.session_state.inventario:
        st.session_state.inventario.append(item)

# ==========================================
# LAYOUT PRINCIPAL
# ==========================================
st.title("🕯️ O MISTÉRIO DA SALA SECRETA")
st.write("---")

# Painel de Status
col_tempo, col_pontos, col_pistas = st.columns(3)
with col_tempo:
    st.metric("⏱️ Tempo", f"{max(0, st.session_state.tempo_restante // 60):02d}:{max(0, st.session_state.tempo_restante % 60):02d}")
with col_pontos:
    st.metric("⭐ Pontos", st.session_state.pontuacao)
with col_pistas:
    st.metric("🔍 Pistas", f"{sum(st.session_state.pistas.values())}/4")

st.write("---")

# Botão Iniciar / Lógica do Tempo (CORRIGIDO)
if not st.session_state.iniciado and not st.session_state.fim_jogo:
    if st.button("▶ INICIAR O JOGO"):
        st.session_state.iniciado = True
        st.session_state.tempo_inicio = time.time()

if st.session_state.iniciado and not st.session_state.fim_jogo:
    # Atualiza o tempo baseado no tempo real decorrido
    tempo_decorrido = int(time.time() - st.session_state.tempo_inicio)
    st.session_state.tempo_restante = 600 - tempo_decorrido
    
    if st.session_state.tempo_restante <= 0:
        st.session_state.fim_jogo = True
        st.session_state.iniciado = False
        st.rerun()
    
    # Atualiza o timer sozinho na tela
    time.sleep(1)
    st.rerun()

# ==========================================
# DIÁRIO DE INVESTIGAÇÃO
# ==========================================
st.subheader("📜 Diário de Investigação")
log_text = "\n\n".join(st.session_state.logs)
st.markdown(f'<div class="log-box">{log_text}</div>', unsafe_allow_html=True)

# ==========================================
# ÁREA DE JOGO (SE INICIADO)
# ==========================================
if st.session_state.iniciado and not st.session_state.fim_jogo:
    st.write("### 🕵️ Ações:")
    
    # Linha 1 de botões
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🪑 Investigar Mesa"):
            log("Você examina a mesa. Está coberta de poeira. Alguém esteve aqui há pouco tempo.")
            st.rerun()

    with col2:
        if st.button("🗄️ Abrir Gaveta"):
            if not st.session_state.chave:
                st.session_state.chave = True
                add_inventario("🔑 Chave Antiga")
                add_pontos(100)
                log("🎉 PARABÉNS! Você encontrou uma chave antiga no fundo da gaveta!")
            else:
                log("A gaveta está vazia agora.")
            st.rerun()

    with col3:
        if st.button("📚 Olhar Estante"):
            if not st.session_state.pistas["2"]:
                st.session_state.pistas["2"] = True
                add_inventario("Número 2 (Livro)")
                add_pontos(50)
                log("Você folheia um livro velho e encontra o número 2 anotado!")
            else:
                log("A estante já foi revirada.")
            st.rerun()

    # Linha 2 de botões
    col4, col5, col6 = st.columns(3)

    with col4:
        if st.button("🚪 Abrir Armário"):
            if not st.session_state.pistas["8"]:
                st.session_state.pistas["8"] = True
                add_inventario("Número 8 (Gaveta Secreta)")
                add_pontos(50)
                log("Você encontra uma gaveta secreta no armário com o número 8!")
            else:
                log("O armário está vazio.")
            st.rerun()

    with col5:
        if st.button("🖼️ Investigar Quadro"):
            if not st.session_state.pistas["5"]:
                st.session_state.pistas["5"] = True
                add_inventario("Número 5 (Atrás do Quadro)")
                add_pontos(50)
                log("Você levanta o quadro e encontra o número 5 pintado na parede!")
            elif not st.session_state.saida:
                if all(st.session_state.pistas.values()) and st.session_state.chave and st.session_state.bilhete:
                    st.session_state.saida = True
                    add_pontos(200)
                    log("🚪 Você encontrou uma PORTA SECRETA atrás do quadro! Use a chave!")
                else:
                    log("Você vê algo atrás do quadro, mas precisa de mais pistas e da chave para abrir.")
            else:
                log("A porta secreta já está aberta.")
            st.rerun()

    with col6:
        if st.button("🔐 Abrir Cofre"):
            if not all(st.session_state.pistas.values()):
                log("O cofre precisa de uma senha de 4 dígitos. Encontre todas as pistas numéricas primeiro!")
            else:
                log("Você tem todas as pistas! Role a página para inserir a senha no teclado do cofre.")
            st.rerun()

    # ==========================================
    # ENIGMA MATEMÁTICO E COFRE (Formulários)
    # ==========================================
    st.write("---")
    
    # Enigma
    if not st.session_state.enigma:
        st.write("### 📄 Papel Antigo Encontrado")
        st.write('*"Quanto é 7 x 6 + 8?"*')
        with st.form("enigma_form"):
            resp = st.text_input("Sua resposta:", key="resp_enigma")
            if st.form_submit_button("Enviar Resposta"):
                if resp.strip() == "50":
                    st.session_state.enigma = True
                    st.session_state.pistas["1"] = True
                    add_inventario("Número 1 (Enigma)")
                    add_pontos(200)
                    log("Excelente! Enigma resolvido! O número 1 foi revelado.")
                    st.rerun()
                else:
                    log("Resposta incorreta no enigma. Tente novamente!")
                    st.rerun()

    # Cofre
    if all(st.session_state.pistas.values()) and not st.session_state.cofre:
        st.write("### 🔐 Teclado do Cofre")
        st.write("Insira a senha de 4 dígitos.")
        with st.form("cofre_form"):
            senha = st.text_input("Senha:", type="password", max_chars=4)
            if st.form_submit_button("Abrir Cofre"):
                if senha == "2581":
                    st.session_state.cofre = True
                    st.session_state.bilhete = True
                    add_inventario("📜 Bilhete do Cofre")
                    add_pontos(300)
                    log("🔓 CLICK! O cofre abriu. Você encontrou um bilhete: 'A saída está atrás do quadro. A chave será sua liberdade!'")
                    st.rerun()
                else:
                    log("Senha incorreta! Tente novamente.")
                    st.rerun()

    # Ação de Escapar
    if st.session_state.saida and st.session_state.chave:
        st.write("---")
        st.write("### 🚪 A PORTA SECRETA ESTÁ ABERTA!")
        if st.button("🔑 USAR A CHAVE E ESCAPAR"):
            st.session_state.fim_jogo = True
            st.session_state.iniciado = False
            st.session_state.vitoria = True
            add_pontos(300)
            st.rerun()

# ==========================================
# INVENTÁRIO
# ==========================================
if st.session_state.iniciado or st.session_state.fim_jogo:
    st.write("---")
    st.write("### 🎒 Inventário")
    if not st.session_state.inventario:
        st.write("Seu inventário está vazio.")
    else:
        for item in st.session_state.inventario:
            st.write(f"- {item}")

# ==========================================
# TELA FINAL (VITÓRIA / DERROTA)
# ==========================================
if st.session_state.fim_jogo:
    st.write("---")
    if st.session_state.vitoria:
        st.balloons()
        st.success("""
        ### 🏆 PARABÉNS! VOCÊ CONSEGUIU ESCAPAR!
        Você desvendou todos os mistérios, encontrou a chave, resolveu os enigmas e abriu o cofre.
        Sua inteligência e capacidade de observação foram fundamentais para conquistar a liberdade!
        **MISSÃO CONCLUÍDA!**
        """)
    else:
        st.error("""
        ### 💀 O TEMPO ACABOU!
        Você não conseguiu escapar da Sala Secreta a tempo.
        Mas não desista! Tente novamente e descubra todos os mistérios!
        """)
    
    st.write(f"**Pontuação Final:** {st.session_state.pontuacao} pontos")
    
    if st.button("🔄 JOGAR NOVAMENTE"):
        # Limpa o estado e reinicia o jogo
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
