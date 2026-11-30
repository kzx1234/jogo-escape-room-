import streamlit as st
import time

# ==========================================
# 1. CONFIGURAÇÃO DA PÁGINA E ESTILO
# ==========================================
st.set_page_config(page_title="O Mistério da Sala Secreta", page_icon="🔍", layout="wide")

st.markdown("""
<style>
    /* Fundo geral e texto */
    .stApp { background-color: #12100e; color: #e8dcc4; font-family: 'Georgia', serif; }
    
    /* Títulos e Subtítulos */
    h1, h2, h3 { color: #d4af37 !important; text-align: center; text-transform: uppercase; letter-spacing: 2px;}
    
    /* Botões da interface */
    .stButton>button {
        background-color: #1e1a16; color: #d4af37;
        border: 2px solid #d4af37; border-radius: 8px;
        padding: 10px 20px; font-weight: bold; transition: all 0.3s ease;
        width: 100%;
    }
    .stButton>button:hover { background-color: #d4af37; color: #12100e; transform: scale(1.02); }
    
    /* Caixas de texto */
    .stTextInput>div>div>input {
        background-color: #000000; color: #d4af37;
        border: 1px solid #d4af37; border-radius: 5px; text-align: center; font-size: 18px;
    }
    
    /* Diário de Investigação (Caixa de log) */
    .diario-box {
        background-color: #0a0806; border-left: 5px solid #d4af37;
        padding: 15px; border-radius: 5px; font-family: 'Courier New', monospace;
        font-size: 14px; height: 250px; overflow-y: auto; margin-bottom: 20px;
        box-shadow: inset 0 0 10px #000;
    }
    
    /* Inventário */
    .inventario-box {
        background-color: #1a1714; border: 1px solid #8a7f70;
        padding: 10px; border-radius: 5px; font-size: 16px;
    }
    
    /* Cartões de Objetos */
    .objeto-card { background-color: #1a1714; border: 1px solid #3a2f24; padding: 10px; border-radius: 5px; text-align: center;}
    
    /* Esconder menus do Streamlit para parecer um app real */
    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. INICIALIZAÇÃO DO ESTADO (SESSION STATE)
# ==========================================
def reiniciar_jogo():
    # Limpa todo o estado
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

if 'iniciado' not in st.session_state:
    # Variáveis de Controle de Jogo
    st.session_state.iniciado = False
    st.session_state.fim_jogo = False
    st.session_state.vitoria = False
    
    # Tempo e Pontuação
    st.session_state.tempo_inicio = 0
    st.session_state.tempo_restante = 600 # 10 minutos
    st.session_state.pontuacao = 0
    
    # Progresso e Flags de Desafios
    st.session_state.chave_encontrada = False
    st.session_state.enigma_resolvido = False
    st.session_state.cofre_aberto = False
    st.session_state.bilhete_obtido = False
    st.session_state.saida_encontrada = False
    st.session_state.dicas_usadas = 0
    
    # Pistas Numéricas (Ordem: 2, 5, 8, 1)
    st.session_state.pista_2 = False
    st.session_state.pista_5 = False
    st.session_state.pista_8 = False
    st.session_state.pista_1 = False
    
    # Inventário e Diário
    st.session_state.inventario = []
    st.session_state.logs = ["A porta está trancada. Um cheiro de mofo paira no ar. Clique em INICIAR para começar a investigar."]

# Funções auxiliares do jogo
def add_log(mensagem):
    st.session_state.logs.insert(0, mensagem)

def add_pontos(pontos, motivo):
    st.session_state.pontuacao += pontos
    add_log(f"⭐ +{pontos} pontos: {motivo}")

def add_inventario(item):
    if item not in st.session_state.inventario:
        st.session_state.inventario.append(item)

# ==========================================
# 3. CONTROLE DO TEMPO
# ==========================================
def atualizar_tempo():
    if st.session_state.iniciado and not st.session_state.fim_jogo:
        tempo_decorrido = int(time.time() - st.session_state.tempo_inicio)
        st.session_state.tempo_restante = 600 - tempo_decorrido
        
        if st.session_state.tempo_restante <= 0:
            st.session_state.tempo_restante = 0
            st.session_state.fim_jogo = True
            st.session_state.iniciado = False
            st.session_state.vitoria = False
            add_log("⏱️ O TEMPO ESGOTOU! A sala silenciou e você ficou preso.")
            st.rerun()
        else:
            # Faz o app rodar sozinho de segundo em segundo
            time.sleep(1)
            st.rerun()

# Chama a atualização do tempo no topo de tudo
atualizar_tempo()

# ==========================================
# 4. CABEÇALHO E STATUS (HUD)
# ==========================================
st.title("🔍 O Mistério da Sala Secreta")

col_hud1, col_hud2, col_hud3, col_hud4 = st.columns(4)
m, s = divmod(max(0, st.session_state.tempo_restante), 60)

with col_hud1:
    # Se o tempo estiver abaixo de 1 minuto, fica vermelho
    cor_tempo = "inverse" if st.session_state.tempo_restante <= 60 else "normal"
    st.metric("Tempo Restante", f"{m:02d}:{s:02d}", delta="Perigo!" if st.session_state.tempo_restante <= 60 else None, delta_color=cor_tempo)
with col_hud2:
    st.metric("Pontuação", st.session_state.pontuacao)
with col_hud3:
    pistas_encontradas = sum([st.session_state.pista_2, st.session_state.pista_5, st.session_state.pista_8, st.session_state.pista_1])
    st.metric("Pistas Numéricas", f"{pistas_encontradas}/4")
with col_hud4:
    desafios = sum([st.session_state.chave_encontrada, st.session_state.enigma_resolvido, st.session_state.cofre_aberto, st.session_state.saida_encontrada])
    st.metric("Desafios Concluídos", f"{desafios}/4")

st.divider()

# ==========================================
# 5. TELA INICIAL
# ==========================================
if not st.session_state.iniciado and not st.session_state.fim_jogo:
    st.subheader("Bem-vindo à Sala Secreta")
    st.write("""
    Você acorda em uma sala antiga, escura e misteriosa. Sua cabeça dói e você não se lembra de como chegou aqui. 
    A única porta está trancada com um cadeado pesado. O tempo está passando...
    
    **O seu objetivo é investigar a sala, resolver os enigmas e escapar antes que o tempo acabe.**
    
    Na parede, uma mensagem escrita com carvão diz: *"A inteligência é a chave da liberdade"*.
    """)
    
    if st.button("▶ INICIAR INVESTIGAÇÃO"):
        st.session_state.iniciado = True
        st.session_state.tempo_inicio = time.time()
        st.session_state.logs = ["Você decide começar a investigar. O relógio está correndo."]
        st.rerun()

# ==========================================
# 6. TELA DE JOGO (SE INICIADO)
# ==========================================
elif st.session_state.iniciado and not st.session_state.fim_jogo:
    
    # Dividindo a tela em duas colunas: Objetos (esquerda) e Diário/Inv (direita)
    col_esq, col_dir = st.columns([2, 1])
    
    with col_esq:
        st.subheader("🕵️ O que você deseja investigar?")
        
        # Linha 1 de objetos
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("🪑 Mesa"): 
                add_log("Você olha a mesa de madeira pesada. Há marcas de dedos na poeira, mas nada escondido embaixo dela.")
                st.rerun()
        with c2:
            if st.button("🗄️ Gaveta"):
                if not st.session_state.chave_encontrada:
                    add_log("Você puxa a gaveta emperrada. No fundo, algo brilha...")
                    add_log("🎉 PARABÉNS! Você encontrou uma CHAVE ANTIGA!")
                    st.session_state.chave_encontrada = True
                    add_inventario("🔑 Chave Antiga")
                    add_pontos(100, "Chave encontrada")
                else:
                    add_log("A gaveta agora está vazia. Você já pegou a chave.")
                st.rerun()
        with c3:
            if st.button("📚 Estante"):
                if not st.session_state.pista_2:
                    add_log("Você folheia vários livros empoeirados. Em um livro de capa preta, um número está escrito à mão.")
                    add_log("🔢 Você encontrou a 1ª Pista Numérica: O NÚMERO 2!")
                    st.session_state.pista_2 = True
                    add_inventario("📖 Pista: Número 2")
                    add_pontos(50, "1ª Pista encontrada")
                else:
                    add_log("Você já revirou todos os livros desta estante. Nada mais aqui.")
                st.rerun()

        # Linha 2 de objetos
        c4, c5, c6 = st.columns(3)
        with c4:
            if st.button("🚪 Armário"):
                if not st.session_state.pista_8:
                    add_log("Ao abrir o armário, uma gaveta falsa se solta da madeira. Dentro dela, um papel com um número.")
                    add_log("🔢 Você encontrou a 3ª Pista Numérica: O NÚMERO 8!")
                    st.session_state.pista_8 = True
                    add_inventario("🗄️ Pista: Número 8")
                    add_pontos(50, "3ª Pista encontrada")
                else:
                    add_log("O armário está vazio agora.")
                st.rerun()
        with c5:
            if st.button("🖼️ Quadro Antigo"):
                if not st.session_state.pista_5:
                    add_log("Você tira o quadro empoeirado da parede para limpar. Atrás dele, alguém pintou um número.")
                    add_log("🔢 Você encontrou a 2ª Pista Numérica: O NÚMERO 5!")
                    st.session_state.pista_5 = True
                    add_inventario("🖼️ Pista: Número 5")
                    add_pontos(50, "2ª Pista encontrada")
                elif not st.session_state.saida_encontrada:
                    # Verifica requisitos para achar a saída
                    if st.session_state.pista_2 and st.session_state.pista_5 and st.session_state.pista_8 and st.session_state.pista_1 and st.session_state.chave_encontrada and st.session_state.bilhete_obtido:
                        add_log("Você empurra o quadro novamente e percebe que a parede cede...")
                        add_log("🚪 Você encontrou uma PORTA SECRETA escondida atrás do quadro! Use a chave para abrir.")
                        st.session_state.saida_encontrada = True
                        add_pontos(200, "Saída Secreta encontrada")
                    else:
                        add_log("Você olha atrás do quadro, mas sente que ainda faltam peças para resolver o quebra-cabeça da sala.")
                else:
                    add_log("A porta secreta está exposta atrás do quadro. Você só precisa usá-la.")
                st.rerun()
        with c6:
            if st.button("📄 Papel na Mesa (Enigma)"):
                if not st.session_state.enigma_resolvido:
                    add_log("Você pega o papel velho sobre a mesa. Há uma conta escrita com tinta vermelha.")
                else:
                    add_log("O papel do enigma está resolvido.")
                st.rerun()

        # Área de Enigma Matemático (se o papel for lido)
        if st.session_state.pista_2 and not st.session_state.enigma_resolvido:
            st.info("📜 **Enigma Matemático:** *'Para descobrir o próximo segredo, resolva: Quanto é 7 x 6 + 8?'*")
            with st.form("form_enigma"):
                resp = st.text_input("Digite a resposta:", key="input_enigma")
                if st.form_submit_button("Validar Resposta"):
                    if resp.strip() == "50":
                        st.session_state.enigma_resolvido = True
                        st.session_state.pista_1 = True
                        add_inventario("📄 Pista: Número 1")
                        add_pontos(200, "Enigma resolvido e 4ª Pista encontrada")
                        add_log("✅ Excelente! Você resolveu o enigma matemático! O NÚMERO 1 foi revelado.")
                        st.rerun()
                    else:
                        add_log("❌ Resposta incorreta. Lembre-se da ordem das operações matemáticas.")
                        st.rerun()

        st.divider()

        # Área do Cofre
        st.subheader("🔐 Cofre de Ferro")
        if not st.session_state.cofre_aberto:
            if st.session_state.pista_2 and st.session_state.pista_5 and st.session_state.pista_8 and st.session_state.pista_1:
                st.success("Você reuniu as 4 pistas numéricas. Insira a senha de 4 dígitos.")
                with st.form("form_cofre"):
                    senha = st.text_input("Senha do Cofre (4 dígitos):", type="password", max_chars=4)
                    if st.form_submit_button("Destrancar Cofre"):
                        if senha == "2581":
                            st.session_state.cofre_aberto = True
                            st.session_state.bilhete_obtido = True
                            add_inventario("📜 Bilhete do Cofre")
                            add_pontos(300, "Cofre aberto")
                            add_log("🔓 CLICK! O cofre se abre. Dentro há um bilhete: 'A saída está atrás do quadro. A chave será sua liberdade!'")
                            st.balloons()
                            st.rerun()
                        else:
                            add_log("❌ Senha incorreta! O mecanismo range, mas não abre.")
                            st.rerun()
            else:
                st.warning("O cofre exige uma senha numérica. Você precisa encontrar as 4 pistas espalhadas pela sala.")
        
        # Ação de Escapar
        if st.session_state.saida_encontrada and st.session_state.chave_encontrada:
            st.warning("🚪 A PORTA SECRETA ESTÁ EXPOSTA. É hora de sair!")
            if st.button("🔑 USAR A CHAVE E ESCAPAR", type="primary"):
                st.session_state.fim_jogo = True
                st.session_state.vitoria = True
                st.session_state.iniciado = False
                add_pontos(500, "Escapou com sucesso!")
                st.rerun()

    # COLUNA DIREITA: DIÁRIO E INVENTÁRIO
    with col_dir:
        st.subheader("🎒 Inventário")
        if not st.session_state.inventario:
            st.markdown('<div class="inventario-box">Vazio. Investigue os objetos.</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="inventario-box">' + "<br>".join([f"• {i}" for i in st.session_state.inventario]) + '</div>', unsafe_allow_html=True)
            
        st.write("")
        st.subheader("💡 Pedir Ajuda")
        if st.button("Preciso de uma Dica (-20 pts)"):
            st.session_state.dicas_usadas += 1
            st.session_state.pontuacao = max(0, st.session_state.pontuacao - 20)
            
            # Dica baseada no progresso
            if not st.session_state.chave_encontrada: dica = "Nem tudo está à vista. Os móveis escondem segredos."
            elif not st.session_state.enigma_resolvido: dica = "A matemática é exata. Multiplique antes de somar."
            elif not all([st.session_state.pista_2, st.session_state.pista_5, st.session_state.pista_8, st.session_state.pista_1]): dica = "Explore CADA canto. Livros, paredes e armários."
            elif not st.session_state.cofre_aberto: dica = "Leia a ordem em que as pistas foram encontradas: Estante, Quadro, Armário, Enigma."
            else: dica = "O bilhete diz claramente onde procurar a saída. E não se esqueça da chave!"
            
            add_log(f"💡 DICA USADA (-20 pts): {dica}")
            st.rerun()

        st.write("")
        st.subheader("📜 Diário de Investigação")
        log_html = "<br><br>".join(st.session_state.logs)
        st.markdown(f'<div class="diario-box">{log_html}</div>', unsafe_allow_html=True)

# ==========================================
# 7. TELA DE FIM DE JOGO (VITÓRIA/DERROTA)
# ==========================================
elif st.session_state.fim_jogo:
    st.divider()
    if st.session_state.vitoria:
        st.balloons()
        st.title("🏆 MISSÃO CONCLUÍDA!")
        st.success(f"""
        **PARABÉNS! VOCÊ CONSEGUIU ESCAPAR!**
        
        Você desvendou todos os mistérios, encontrou a chave, resolveu os enigmas e abriu o cofre.
        Sua inteligência e capacidade de observação foram fundamentais para conquistar a liberdade!
        
        **Pontuação Final:** {st.session_state.pontuacao} pontos
        **Dicas utilizadas:** {st.session_state.dicas_usadas}
        """)
    else:
        st.title("💀 O TEMPO ACABOU")
        st.error(f"""
        **Você não conseguiu escapar da Sala Secreta a tempo.**
        
        A escuridão tomou conta da sala. Mas não desista! Tente novamente e descubra todos os mistérios!
        
        **Pontuação Final:** {st.session_state.pontuacao} pontos
        """)
        
    if st.button("🔄 JOGAR NOVAMENTE", type="primary"):
        reiniciar_jogo()
