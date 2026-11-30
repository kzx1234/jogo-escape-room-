import streamlit as st
import time

# ==========================================
# CONFIGURAÇÃO E ESTILO
# ==========================================
st.set_page_config(page_title="Sala Secreta", page_icon="🔍", layout="wide")

st.markdown("""
<style>
    /* Estilização Global */
    .stApp { background-color: #0f0c0a; color: #d4c4a8; font-family: 'Georgia', serif; }
    h1, h2, h3 { color: #c9a84c !important; text-align: center; }
    
    /* Botões */
    .stButton>button {
        background-color: #1a1512; color: #c9a84c;
        border: 2px solid #c9a84c; border-radius: 6px;
        padding: 10px 15px; font-weight: bold; width: 100%; transition: 0.2s;
    }
    .stButton>button:hover { background-color: #c9a84c; color: #0f0c0a; }
    
    /* Inputs */
    .stTextInput>div>div>input {
        background-color: #050403; color: #c9a84c;
        border: 1px solid #c9a84c; text-align: center;
    }
    
    /* Painéis */
    .painel-log {
        background-color: #050403; border-left: 4px solid #c9a84c;
        padding: 15px; height: 300px; overflow-y: auto; font-size: 14px;
        font-family: monospace; margin-top: 10px;
    }
    .painel-inv {
        background-color: #15110e; border: 1px solid #5a4a3a;
        padding: 15px; border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# ESTADO INICIAL (Só roda uma vez)
# ==========================================
if 'tela' not in st.session_state:
    st.session_state.tela = "inicio"
    st.session_state.tempo_inicio = 0
    st.session_state.pontos = 0
    st.session_state.inventario = []
    st.session_state.diario = ["Você acordou na sala. O relógio está correndo."]
    
    # Flags de Progresso
    st.session_state.tem_chave = False
    st.session_state.tem_pista2 = False
    st.session_state.tem_pista5 = False
    st.session_state.tem_pista8 = False
    st.session_state.tem_pista1 = False
    st.session_state.enigma_ok = False
    st.session_state.cofre_ok = False
    st.session_state.saida_ok = False

def registrar(msg, pts=0):
    st.session_state.diario.insert(0, msg)
    if pts > 0:
        st.session_state.pontos += pts
        st.session_state.diario.insert(1, f"⭐ +{pts} pontos.")

def add_item(item):
    if item not in st.session_state.inventario:
        st.session_state.inventario.append(item)

# ==========================================
# TELA 1: INÍCIO
# ==========================================
if st.session_state.tela == "inicio":
    st.title("🕯️ O Mistério da Sala Secreta")
    st.markdown("---")
    st.markdown("""
    Você acorda em uma sala escura. A porta está trancada com um cadeado pesado.
    Há uma mesa, uma gaveta, uma estante, um armário e um quadro.
    
    **Seu objetivo:** Escapar antes que o tempo acabe.
    """)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("▶ COMEÇAR O JOGO", use_container_width=True):
            st.session_state.tela = "jogo"
            st.session_state.tempo_inicio = time.time()
            st.rerun()

# ==========================================
# TELA 2: JOGO (LOOP PRINCIPAL)
# ==========================================
elif st.session_state.tela == "jogo":
    
    # --- Lógica do Tempo ---
    tempo_passado = int(time.time() - st.session_state.tempo_inicio)
    tempo_restante = 600 - tempo_passado
    
    if tempo_restante <= 0:
        st.session_state.tela = "derrota"
        st.rerun()
        
    # --- HUD ---
    m, s = divmod(tempo_restante, 60)
    cor_tempo = "red" if tempo_restante <= 60 else "#c9a84c"
    
    col_t, col_p = st.columns(2)
    col_t.markdown(f"<h3 style='color:{cor_tempo}; text-align:left;'>⏱️ Tempo: {m:02d}:{s:02d}</h3>", unsafe_allow_html=True)
    col_p.markdown(f"<h3 style='color:#c9a84c; text-align:right;'>⭐ Pontos: {st.session_state.pontos}</h3>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # --- Layout do Jogo ---
    col_esq, col_dir = st.columns([2, 1])
    
    with col_esq:
        st.subheader("Investigar Objetos")
        
        # Linha 1
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("🪑 Mesa"): 
                registrar("Você olha a mesa. Apenas poeira e marcas antigas.")
                st.rerun()
        with c2:
            if st.button("🗄️ Gaveta"):
                if not st.session_state.tem_chave:
                    st.session_state.tem_chave = True
                    add_item("🔑 Chave Antiga")
                    registrar("🎉 Você encontrou uma CHAVE ANTIGA escondida na gaveta!", 100)
                else:
                    registrar("A gaveta está vazia.")
                st.rerun()
        with c3:
            if st.button("📚 Estante"):
                if not st.session_state.tem_pista2:
                    st.session_state.tem_pista2 = True
                    add_item("Número 2")
                    registrar("🔢 Você encontrou o NÚMERO 2 em um livro antigo!", 50)
                else:
                    registrar("Você já olhou todos os livros.")
                st.rerun()

        # Linha 2
        c4, c5, c6 = st.columns(3)
        with c4:
            if st.button("🚪 Armário"):
                if not st.session_state.tem_pista8:
                    st.session_state.tem_pista8 = True
                    add_item("Número 8")
                    registrar("🔢 Você encontrou o NÚMERO 8 em um fundo falso no armário!", 50)
                else:
                    registrar("O armário está vazio.")
                st.rerun()
        with c5:
            if st.button("🖼️ Quadro"):
                if not st.session_state.tem_pista5:
                    st.session_state.tem_pista5 = True
                    add_item("Número 5")
                    registrar("🔢 Você encontrou o NÚMERO 5 atrás do quadro!", 50)
                elif not st.session_state.saida_ok:
                    if st.session_state.cofre_ok and st.session_state.tem_chave:
                        st.session_state.saida_ok = True
                        registrar("🚪 Você empurrou o quadro e achou uma PORTA SECRETA!", 200)
                    else:
                        registrar("Há uma passagem atrás do quadro, mas você precisa de mais pistas.")
                st.rerun()
        with c6:
            if st.button("📄 Enigma"):
                registrar("Você olha o papel na mesa.")
                st.rerun()

        st.markdown("---")
        
        # --- Áreas de Enigma e Cofre ---
        if st.session_state.tem_pista2 and not st.session_state.enigma_ok:
            st.info("📜 **Enigma Matemático:** *Quanto é 7 x 6 + 8?*")
            with st.form("form_enigma"):
                resp = st.text_input("Resposta:")
                if st.form_submit_button("Enviar"):
                    if resp.strip() == "50":
                        st.session_state.enigma_ok = True
                        st.session_state.tem_pista1 = True
                        add_item("Número 1")
                        registrar("✅ Correto! Você resolveu o enigma e achou o NÚMERO 1.", 200)
                        st.rerun()
                    else:
                        registrar("❌ Incorreto.")
                        st.rerun()
                        
        if all([st.session_state.tem_pista2, st.session_state.tem_pista5, st.session_state.tem_pista8, st.session_state.tem_pista1]) and not st.session_state.cofre_ok:
            st.warning("🔐 **Cofre de Ferro:** Insira a senha de 4 dígitos.")
            with st.form("form_cofre"):
                senha = st.text_input("Senha:", type="password", max_chars=4)
                if st.form_submit_button("Abrir Cofre"):
                    if senha == "2581":
                        st.session_state.cofre_ok = True
                        add_item("📜 Bilhete do Cofre")
                        registrar("🔓 CLICK! O cofre abriu. O bilhete diz: 'A saída está atrás do quadro'.", 300)
                        st.balloons()
                        st.rerun()
                    else:
                        registrar("❌ Senha incorreta.")
                        st.rerun()

        # --- Botão Final de Fuga ---
        if st.session_state.saida_ok and st.session_state.tem_chave:
            st.success("A PORTA SECRETA ESTÁ ABERTA.")
            if st.button("🔑 USAR CHAVE E ESCAPAR", use_container_width=True):
                st.session_state.tela = "vitoria"
                registrar("Você escapou da sala!", 500)
                st.rerun()

    with col_dir:
        st.subheader("🎒 Inventário")
        if st.session_state.inventario:
            st.markdown('<div class="painel-inv">' + "<br>".join([f"• {i}" for i in st.session_state.inventario]) + '</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="painel-inv">Vazio.</div>', unsafe_allow_html=True)
            
        st.write("")
        
        st.subheader("📜 Diário")
        html_log = "<br><br>".join(st.session_state.diario[:10]) # Mostra os últimos 10
        st.markdown(f'<div class="painel-log">{html_log}</div>', unsafe_allow_html=True)
        
        st.write("")
        if st.button("🔄 Reiniciar Jogo"):
            st.session_state.clear()
            st.rerun()

# ==========================================
# TELA 3: VITÓRIA
# ==========================================
elif st.session_state.tela == "vitoria":
    st.balloons()
    st.title("🏆 PARABÉNS! VOCÊ ESCAPOU!")
    st.success(f"Você resolveu todos os mistérios com **{st.session_state.pontos} pontos**.")
    if st.button("Jogar Novamente"):
        st.session_state.clear()
        st.rerun()

# ==========================================
# TELA 4: DERROTA
# ==========================================
elif st.session_state.tela == "derrota":
    st.title("💀 O TEMPO ACABOU")
    st.error("A escuridão tomou conta da sala. Você falhou em escapar a tempo.")
    if st.button("Tentar Novamente"):
        st.session_state.clear()
        st.rerun()
