# -*- coding: utf-8 -*-
"""
============================================================
 O MISTÉRIO DA SALA SECRETA
 Jogo de Escape Room em Python + Tkinter
============================================================
 Requer: tkinter (nativo), pillow (pip install pillow)
 Autor: Projeto Educacional
============================================================
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import time

try:
    from PIL import Image, ImageTk
    PIL_DISPONIVEL = True
except ImportError:
    PIL_DISPONIVEL = False


# ============================================================
#  CONSTANTES / CONFIGURAÇÕES GLOBAIS
# ============================================================
TEMPO_TOTAL = 600          # 10 minutos em segundos
COR_FUNDO   = "#1a1410"
COR_PAINEL  = "#2b2118"
COR_DOURADO = "#d4af37"
COR_TEXTO   = "#e8dcc4"
COR_VERDE   = "#6fbf73"
COR_VERMELHO= "#e74c3c"
COR_CINZA   = "#8a7f70"

FONTE_TITULO = ("Georgia", 22, "bold")
FONTE_SUB    = ("Georgia", 12, "bold")
FONTE_NORMAL = ("Georgia", 11)
FONTE_MONO   = ("Consolas", 11, "bold")


# ============================================================
#  CLASSE PRINCIPAL DO JOGO
# ============================================================
class SalaSecreta:
    def __init__(self, root):
        self.root = root
        self.root.title("O Mistério da Sala Secreta")
        self.root.geometry("1100x750")
        self.root.minsize(1000, 700)
        self.root.configure(bg=COR_FUNDO)

        # ------------------ Estado do jogo ------------------
        self.tempo_restante = TEMPO_TOTAL
        self.timer_job = None
        self.pontuacao = 0
        self.tentativas_enigma = 0
        self.tentativas_senha = 0
        self.dicas_usadas = 0
        self.iniciado = False
        self.terminou = False

        # Flags de progresso
        self.chave_encontrada = False
        self.enigma_resolvido = False
        self.pistas = {"2": False, "5": False, "8": False, "1": False}
        self.cofre_aberto = False
        self.bilhete_obtido = False
        self.saida_encontrada = False
        self.jogador_escapou = False

        # Inventário
        self.inventario = []

        # Locais já investigados (para mensagens)
        self.investigados = set()

        # ------------------ Construção da UI ------------------
        self._construir_interface()
        self._atualizar_hud()
        self._log("Você acorda em uma sala antiga e escura...\n"
                  "A porta está trancada. O tempo está passando!\n"
                  "Clique em INICIAR para começar.")

    # ========================================================
    #  CONSTRUÇÃO DA INTERFACE
    # ========================================================
    def _construir_interface(self):
        # ---- Cabeçalho ----
        header = tk.Frame(self.root, bg=COR_PAINEL, height=70)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)

        tk.Label(header, text="🔍 O MISTÉRIO DA SALA SECRETA",
                 font=FONTE_TITULO, bg=COR_PAINEL, fg=COR_DOURADO
                 ).pack(side="left", padx=20)

        self.lbl_timer = tk.Label(header, text="⏱ 10:00",
                                  font=("Consolas", 20, "bold"),
                                  bg=COR_PAINEL, fg=COR_DOURADO)
        self.lbl_timer.pack(side="right", padx=20)

        # ---- Barra de status (pontos / desafios / tentativas) ----
        status = tk.Frame(self.root, bg=COR_FUNDO, height=40)
        status.pack(fill="x", side="top")
        status.pack_propagate(False)

        self.lbl_pontos = tk.Label(status, text="⭐ Pontos: 0",
                                   font=FONTE_SUB, bg=COR_FUNDO, fg=COR_DOURADO)
        self.lbl_pontos.pack(side="left", padx=20)

        self.lbl_desafios = tk.Label(status, text="🎯 Desafios: 0/6",
                                     font=FONTE_SUB, bg=COR_FUNDO, fg=COR_TEXTO)
        self.lbl_desafios.pack(side="left", padx=20)

        self.lbl_tent = tk.Label(status, text="🎲 Tentativas: 0",
                                 font=FONTE_SUB, bg=COR_FUNDO, fg=COR_TEXTO)
        self.lbl_tent.pack(side="left", padx=20)

        # ---- Corpo principal ----
        corpo = tk.Frame(self.root, bg=COR_FUNDO)
        corpo.pack(fill="both", expand=True, padx=10, pady=10)

        # Esquerda: área da sala + log
        esquerda = tk.Frame(corpo, bg=COR_FUNDO)
        esquerda.pack(side="left", fill="both", expand=True)

        # Moldura da "sala"
        self.canvas_sala = tk.Canvas(esquerda, bg="#0d0a07",
                                     height=380, highlightthickness=2,
                                     highlightbackground=COR_DOURADO)
        self.canvas_sala.pack(fill="x", padx=5, pady=(0, 8))
        self._desenhar_sala()

        # Log de mensagens
        frame_log = tk.Frame(esquerda, bg=COR_PAINEL,
                             highlightthickness=2, highlightbackground=COR_DOURADO)
        frame_log.pack(fill="both", expand=True, padx=5)

        tk.Label(frame_log, text="📜 Diário de Investigação",
                 font=FONTE_SUB, bg=COR_PAINEL, fg=COR_DOURADO
                 ).pack(anchor="w", padx=10, pady=5)

        self.txt_log = tk.Text(frame_log, bg="#0d0a07", fg=COR_TEXTO,
                               font=FONTE_NORMAL, wrap="word",
                               height=10, bd=0, padx=10, pady=10)
        self.txt_log.pack(fill="both", expand=True, padx=5, pady=(0, 5))

        # Direita: botões de ação + inventário
        direita = tk.Frame(corpo, bg=COR_FUNDO, width=340)
        direita.pack(side="right", fill="y", padx=(8, 0))
        direita.pack_propagate(False)

        # Ações
        frame_acoes = tk.Frame(direita, bg=COR_PAINEL,
                               highlightthickness=2, highlightbackground=COR_DOURADO)
        frame_acoes.pack(fill="x", pady=(0, 8))

        tk.Label(frame_acoes, text="🕯 INVESTIGAR",
                 font=FONTE_SUB, bg=COR_PAINEL, fg=COR_DOURADO
                 ).pack(pady=6)

        botoes = [
            ("🪑  Mesa",             self.investigar_mesa),
            ("🗄  Gaveta",           self.investigar_gaveta),
            ("📚  Estante de Livros", self.investigar_estante),
            ("🚪  Armário",          self.investigar_armario),
            ("🖼  Quadro Antigo",    self.investigar_quadro),
            ("🔐  Cofre",            self.abrir_cofre_ui),
            ("📄  Papel do Enigma",  self.abrir_enigma_ui),
        ]
        for texto, cmd in botoes:
            tk.Button(frame_acoes, text=texto, command=cmd,
                      bg=COR_FUNDO, fg=COR_TEXTO, font=FONTE_NORMAL,
                      activebackground=COR_DOURADO, activeforeground=COR_FUNDO,
                      bd=0, relief="flat", pady=6, cursor="hand2"
                      ).pack(fill="x", padx=8, pady=2)

        # Inventário
        frame_inv = tk.Frame(direita, bg=COR_PAINEL,
                             highlightthickness=2, highlightbackground=COR_DOURADO)
        frame_inv.pack(fill="both", expand=True)

        tk.Label(frame_inv, text="🎒 INVENTÁRIO",
                 font=FONTE_SUB, bg=COR_PAINEL, fg=COR_DOURADO
                 ).pack(pady=6)

        self.lst_inventario = tk.Listbox(
            frame_inv, bg="#0d0a07", fg=COR_TEXTO,
            font=FONTE_NORMAL, bd=0, highlightthickness=0,
            selectbackground=COR_DOURADO, selectforeground=COR_FUNDO
        )
        self.lst_inventario.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        # ---- Rodapé: botões de controle ----
        rodape = tk.Frame(self.root, bg=COR_PAINEL, height=55)
        rodape.pack(fill="x", side="bottom")
        rodape.pack_propagate(False)

        def botao_rodape(texto, cmd, cor=COR_DOURADO, fg=COR_FUNDO):
            return tk.Button(rodape, text=texto, command=cmd,
                             bg=cor, fg=fg, font=FONTE_SUB,
                             activebackground=COR_TEXTO, activeforeground=COR_FUNDO,
                             bd=0, relief="flat", padx=18, pady=8, cursor="hand2")

        self.btn_iniciar = botao_rodape("▶ INICIAR", self.iniciar_jogo, COR_VERDE, "#0d0a07")
        self.btn_iniciar.pack(side="left", padx=10, pady=10)

        botao_rodape("💡 PRECISO DE UMA DICA", self.mostrar_dica, COR_DOURADO).pack(side="left", padx=5, pady=10)
        botao_rodape("🔄 REINICIAR", self.reiniciar_jogo, "#a0522d", COR_TEXTO).pack(side="right", padx=10, pady=10)

    # ========================================================
    #  DESENHO DA SALA (Canvas)
    # ========================================================
    def _desenhar_sala(self):
        c = self.canvas_sala
        c.delete("all")
        w, h = 800, 380

        # Fundo: tentativa de carregar imagem
        if PIL_DISPONIVEL:
            try:
                img = Image.open("fundo.jpg").resize((w, h))
                self._bg_img = ImageTk.PhotoImage(img)
                c.create_image(0, 0, anchor="nw", image=self._bg_img)
                # Escurecer com retângulo semitransparente (Tkinter não suporta alpha,
                # então apenas desenhamos detalhes por cima)
            except Exception:
                self._desenhar_cenario_vetorial(c, w, h)
        else:
            self._desenhar_cenario_vetorial(c, w, h)

        # Objetos clicáveis (retângulos + labels)
        objetos = [
            ("MESA",    80, 260, 180, 340, self.investigar_mesa),
            ("GAVETA", 270, 300, 360, 340, self.investigar_gaveta),
            ("ESTANTE",400, 120, 500, 340, self.investigar_estante),
            ("ARMÁRIO",540, 160, 640, 340, self.investigar_armario),
            ("QUADRO", 670, 100, 770, 200, self.investigar_quadro),
        ]
        for nome, x1, y1, x2, y2, cmd in objetos:
            tag = f"obj_{nome}"
            c.create_rectangle(x1, y1, x2, y2,
                               outline=COR_DOURADO, width=2,
                               fill="", tags=tag)
            c.create_text((x1+x2)//2, (y1+y2)//2,
                          text=nome, fill=COR_DOURADO,
                          font=("Georgia", 9, "bold"), tags=tag)
            c.tag_bind(tag, "<Button-1>", lambda e, fn=cmd: fn())
            c.tag_bind(tag, "<Enter>", lambda e: c.config(cursor="hand2"))
            c.tag_bind(tag, "<Leave>", lambda e: c.config(cursor=""))

        # Cofre (objeto à parte)
        c.create_rectangle(200, 200, 260, 260, outline=COR_DOURADO,
                           width=2, fill="", tags="obj_COFRE")
        c.create_text(230, 230, text="COFRE", fill=COR_DOURADO,
                      font=("Georgia", 9, "bold"), tags="obj_COFRE")
        c.tag_bind("obj_COFRE", "<Button-1>", lambda e: self.abrir_cofre_ui())

        # Mensagem na parede
        c.create_text(400, 40,
                      text='"Observar. Investigar. Resolver. Escapar."',
                      fill=COR_DOURADO, font=("Georgia", 12, "italic"))

    def _desenhar_cenario_vetorial(self, c, w, h):
        # Piso e paredes em tons de marrom
        c.create_rectangle(0, 0, w, h*0.7, fill="#241a12", outline="")
        c.create_rectangle(0, h*0.7, w, h, fill="#1a1109", outline="")
        # Textura sutil
        for i in range(0, w, 40):
            c.create_line(i, h*0.7, i, h, fill="#100a05")
        for i in range(0, h*7//10, 40):
            c.create_line(0, i, w, i, fill="#2a1e14")

    # ========================================================
    #  HUD / LOG / INVENTÁRIO
    # ========================================================
    def _atualizar_hud(self):
        self.lbl_pontos.config(text=f"⭐ Pontos: {self.pontuacao}")
        concluidos = self._contar_desafios()
        self.lbl_desafios.config(text=f"🎯 Desafios: {concluidos}/6")
        self.lbl_tent.config(
            text=f"🎲 Tentativas: {self.tentativas_enigma + self.tentativas_senha}")
        # Timer
        m, s = divmod(max(self.tempo_restante, 0), 60)
        cor = COR_VERMELHO if self.tempo_restante <= 60 else COR_DOURADO
        self.lbl_timer.config(text=f"⏱ {m:02d}:{s:02d}", fg=cor)

    def _contar_desafios(self):
        return sum([
            self.chave_encontrada,
            self.enigma_resolvido,
            all(self.pistas.values()),
            self.cofre_aberto,
            self.bilhete_obtido,
            self.saida_encontrada,
        ])

    def _log(self, msg):
        self.txt_log.insert("end", msg + "\n\n")
        self.txt_log.see("end")

    def _adicionar_item(self, item):
        if item not in self.inventario:
            self.inventario.append(item)
            self.lst_inventario.insert("end", f"• {item}")

    def _add_pontos(self, p, motivo=""):
        self.pontuacao += p
        self._atualizar_hud()
        if motivo:
            self._log(f"⭐ +{p} pontos ({motivo})")

    # ========================================================
    #  CONTROLE DE TEMPO
    # ========================================================
    def iniciar_jogo(self):
        if self.iniciado:
            return
        self.iniciado = True
        self.btn_iniciar.config(state="disabled", text="▶ EM ANDAMENTO")
        self._log("⏱ O cronômetro começou! Você tem 10 minutos para escapar.")
        self._tick()

    def _tick(self):
        if not self.iniciado or self.terminou:
            return
        self._atualizar_hud()
        if self.tempo_restante <= 0:
            self._derrota()
            return
        self.tempo_restante -= 1
        self.timer_job = self.root.after(1000, self._tick)

    def _parar_timer(self):
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

    # ========================================================
    #  DESAFIO 1 - INVESTIGAR OBJETOS
    # ========================================================
    def _verificar_inicio(self):
        if not self.iniciado:
            messagebox.showwarning("Ainda não começou",
                                   "Clique em ▶ INICIAR antes de investigar!")
            return False
        if self.terminou:
            return False
        return True

    def investigar_mesa(self):
        if not self._verificar_inicio():
            return
        self._log("🪑 Você examina a mesa. Está coberta de poeira. "
                  "Há marcas de dedos recentes... Alguém esteve aqui há pouco.")

    def investigar_gaveta(self):
        if not self._verificar_inicio():
            return
        if not self.chave_encontrada:
            self._log("🗄 Você abre a gaveta e vê papéis velhos...\n"
                      "Você encontrou algo escondido no fundo da gaveta...")
            self._encontrar_chave()
        else:
            self._log("🗄 A gaveta está vazia agora — você já pegou a chave.")

    def _encontrar_chave(self):
        self.chave_encontrada = True
        self._adicionar_item("🔑 Chave Antiga")
        self._add_pontos(100, "Chave encontrada!")
        self._log("🎉 PARABÉNS! Você encontrou uma chave antiga!\n"
                  "(Adicionada ao inventário)")

    def investigar_estante(self):
        if not self._verificar_inicio():
            return
        if not self.pistas["2"]:
            self.pistas["2"] = True
            self._adicionar_item("📖 Número 2 (livro)")
            self._add_pontos(50, "Pista numérica 2")
            self._log("📚 Você folheia um livro velho e encontra o número "
                      "2 escrito à mão na última página!")
        else:
            self._log("📚 A estante está empoeirada. Você já pegou a pista do livro.")

    def investigar_armario(self):
        if not self._verificar_inicio():
            return
        if not self.pistas["8"]:
            self.pistas["8"] = True
            self._adicionar_item("🗄 Número 8 (gaveta secreta)")
            self._add_pontos(50, "Pista numérica 8")
            self._log("🚪 Ao abrir o armário, uma gaveta secreta se revela!\n"
                      "Dentro dela, o número 8 brilha em dourado.")
        else:
            self._log("🚪 O armário está vazio agora — você já encontrou o 8.")

    def investigar_quadro(self):
        if not self._verificar_inicio():
            return
        # Primeiro revela o número 5 (se ainda não tem)
        if not self.pistas["5"]:
            self.pistas["5"] = True
            self._adicionar_item("🖼 Número 5 (atrás do quadro)")
            self._add_pontos(50, "Pista numérica 5")
            self._log("🖼 Você levanta o quadro antigo e encontra, atrás dele, "
                      "o número 5 pintado na parede!")
            return

        # Depois de ter todas as pistas, revela a porta secreta
        if not self.saida_encontrada:
            if not all(self.pistas.values()):
                faltam = [k for k, v in self.pistas.items() if not v]
                self._log("🖼 Você examina o quadro com atenção. Ele parece "
                          "esconder algo... mas você precisa reunir todas as "
                          "pistas numéricas primeiro.")
                return
            self.saida_encontrada = True
            self._add_pontos(200, "Saída encontrada!")
            self._log("🚪 Você encontrou uma porta secreta escondida atrás "
                      "do quadro!\n"
                      "Agora você precisa usar a chave para abrir a porta...")
            self._tentar_escapar()

    # ========================================================
    #  DESAFIO 2 - ENIGMA MATEMÁTICO
    # ========================================================
    def abrir_enigma_ui(self):
        if not self._verificar_inicio():
            return
        if self.enigma_resolvido:
            messagebox.showinfo("Enigma",
                                "Você já resolveu este enigma!")
            return
        if self.tentativas_enigma >= 3:
            messagebox.showerror("Enigma",
                                 "Você esgotou as tentativas do enigma.\n"
                                 "Reinicie o jogo para tentar novamente.")
            return

        resp = simpledialog.askstring(
            "📄 Papel do Enigma",
            "Um papel antigo diz:\n\n"
            "\"Para descobrir o próximo segredo, resolva:\n"
            "Quanto é 7 x 6 + 8?\"\n\n"
            "Digite a resposta:"
        )
        if resp is None:
            return
        resp = resp.strip()
        if not resp.isdigit():
            messagebox.showerror("Erro", "Digite apenas números!")
            return

        self.tentativas_enigma += 1
        self._atualizar_hud()

        if int(resp) == 50:
            self.enigma_resolvido = True
            self.pistas["1"] = True
            self._adicionar_item("📄 Enigma resolvido")
            self._adicionar_item("1️⃣ Número 1 (revelado pelo enigma)")
            self._add_pontos(150, "Enigma resolvido")
            self._add_pontos(50, "Pista numérica 1")
            messagebox.showinfo(
                "✔ Correto!",
                "Excelente! Você resolveu o enigma matemático!\n"
                "Uma nova pista foi revelada: o número 1."
            )
            self._log("📄 Excelente! Você resolveu o enigma matemático!\n"
                      "Uma nova pista foi revelada (o número 1).")
        else:
            restam = 3 - self.tentativas_enigma
            if restam > 0:
                messagebox.showwarning(
                    "✘ Incorreto",
                    f"Resposta incorreta. Tente novamente!\n"
                    f"Tentativas restantes: {restam}"
                )
                self._log(f"📄 Resposta incorreta no enigma ({resp}). "
                          f"Restam {restam} tentativa(s).")
            else:
                messagebox.showerror(
                    "Tentativas esgotadas",
                    "Você esgotou as tentativas do enigma.\n"
                    "Reinicie o jogo para tentar novamente."
                )
                self._log("📄 Você esgotou as tentativas do enigma. "
                          "Reinicie o jogo.")

    # ========================================================
    #  DESAFIO 3 & 4 - COFRE
    # ========================================================
    def abrir_cofre_ui(self):
        if not self._verificar_inicio():
            return
        if self.cofre_aberto:
            messagebox.showinfo("Cofre",
                                "O cofre já está aberto. Pegue o bilhete!")
            self._mostrar_bilhete()
            return
        if not all(self.pistas.values()):
            faltam = [k for k, v in self.pistas.items() if not v]
            messagebox.showwarning(
                "Cofre bloqueado",
                "Você ainda não reuniu todas as pistas numéricas!\n"
                f"Faltam: {', '.join(faltam)}"
            )
            return
        if self.tentativas_senha >= 3:
            messagebox.showerror("Cofre",
                                 "Tentativas de senha esgotadas.\n"
                                 "Reinicie o jogo.")
            return

        senha = simpledialog.askstring(
            "🔐 Cofre Antigo",
            "O cofre exige uma senha de 4 dígitos.\n"
            "Reúna as pistas numéricas na ordem correta:\n"
            "(1º livro → 2º quadro → 3º gaveta secreta → 4º enigma)\n\n"
            "Digite a senha:",
            show="*"
        )
        if senha is None:
            return
        senha = senha.strip()
        if not senha.isdigit() or len(senha) != 4:
            messagebox.showerror("Erro", "A senha deve ter exatamente 4 dígitos numéricos!")
            return

        self.tentativas_senha += 1
        self._atualizar_hud()

        if senha == "2581":
            self._cofre_desbloqueado()
        else:
            restam = 3 - self.tentativas_senha
            if restam > 0:
                messagebox.showerror(
                    "Senha incorreta",
                    f"Senha incorreta!\nTentativas restantes: {restam}"
                )
                self._log(f"🔐 Senha incorreta ({senha}). "
                          f"Restam {restam} tentativa(s).")
            else:
                messagebox.showerror(
                    "Tentativas esgotadas",
                    "Você esgotou as tentativas de senha.\n"
                    "Reinicie o jogo."
                )
                self._log("🔐 Tentativas de senha esgotadas.")

    def _cofre_desbloqueado(self):
        self.cofre_aberto = True
        self._add_pontos(200, "Cofre aberto!")
        messagebox.showinfo(
            "🔓 COFRE ABERTO!",
            "CLICK! O cofre se abre com um estalo.\n"
            "Dentro dele há um bilhete antigo."
        )
        self._log("🔓 CLICK! O cofre se abre! Você encontrou um bilhete.")
        self._mostrar_bilhete()

    def _mostrar_bilhete(self):
        if self.bilhete_obtido:
            messagebox.showinfo(
                "📜 Bilhete do Cofre",
                "\"A saída está mais perto do que você imagina.\n"
                "Procure atrás do quadro antigo.\n"
                "A chave que você encontrou será sua liberdade!\""
            )
            return
        self.bilhete_obtido = True
        self._adicionar_item("📜 Bilhete do Cofre")
        self._add_pontos(100, "Bilhete encontrado")
        messagebox.showinfo(
            "📜 Bilhete do Cofre",
            "\"A saída está mais perto do que você imagina.\n"
            "Procure atrás do quadro antigo.\n"
            "A chave que você encontrou será sua liberdade!\"\n\n"
            "(Bilhete adicionado ao inventário)"
        )
        self._log("📜 Bilhete obtido: \"A saída está atrás do quadro antigo...\"")

    # ========================================================
    #  DESAFIO 5 - SAÍDA
    # ========================================================
    def _tentar_escapar(self):
        # Verifica todos os requisitos
        if not self.chave_encontrada:
            messagebox.showwarning("Falta a chave",
                                   "Você precisa da chave antiga para abrir a porta!")
            return
        if not self.cofre_aberto:
            messagebox.showwarning("Cofre fechado",
                                   "Você precisa abrir o cofre primeiro!")
            return
        if not self.bilhete_obtido:
            messagebox.showwarning("Falta o bilhete",
                                   "Pegue o bilhete dentro do cofre!")
            return

        # Tudo pronto — vitória!
        self._vitoria()

    # ========================================================
    #  VITÓRIA / DERROTA
    # ========================================================
    def _vitoria(self):
        self.terminou = True
        self.jogador_escapou = True
        self._parar_timer()
        self._add_pontos(300, "Escapou antes do tempo!")
        tempo_usado = TEMPO_TOTAL - max(self.tempo_restante, 0)
        m, s = divmod(tempo_usado, 60)
        tentativas_total = self.tentativas_enigma + self.tentativas_senha

        texto = (
            "PARABÉNS! VOCÊ CONSEGUIU ESCAPAR!\n\n"
            "Você desvendou todos os mistérios, encontrou a chave,\n"
            "resolveu os enigmas e abriu o cofre.\n\n"
            "Sua inteligência e capacidade de observação foram\n"
            "fundamentais para conquistar a liberdade!\n\n"
            "MISSÃO CONCLUÍDA!\n\n"
            f"⏱ Tempo utilizado: {m:02d}:{s:02d}\n"
            f"⭐ Pontuação final: {self.pontuacao}\n"
            f"🎲 Tentativas totais: {tentativas_total}\n"
            f"💡 Dicas usadas: {self.dicas_usadas}"
        )
        self._log("🎉🎉🎉 VOCÊ ESCAPOU DA SALA SECRETA! 🎉🎉🎉")
        messagebox.showinfo("🏆 VITÓRIA!", texto)
        self._tela_final(vitoria=True, texto=texto)

    def _derrota(self):
        self.terminou = True
        self._parar_timer()
        texto = (
            "O TEMPO ACABOU!\n\n"
            "Você não conseguiu escapar da Sala Secreta a tempo.\n"
            "Mas não desista! Tente novamente e descubra todos\n"
            "os mistérios!\n\n"
            f"⭐ Pontuação final: {self.pontuacao}"
        )
        self._log("⏱ O TEMPO ACABOU! Você não conseguiu escapar.")
        messagebox.showerror("⏱ Tempo Esgotado", texto)
        self._tela_final(vitoria=False, texto=texto)

    def _tela_final(self, vitoria, texto):
        janela = tk.Toplevel(self.root)
        janela.title("Vitória!" if vitoria else "Derrota")
        janela.configure(bg=COR_FUNDO)
        janela.geometry("520x520")
        janela.transient(self.root)
        janela.grab_set()

        cor = COR_DOURADO if vitoria else COR_VERMELHO
        icone = "🏆" if vitoria else "💀"

        tk.Label(janela, text=icone, font=("Georgia", 60),
                 bg=COR_FUNDO, fg=cor).pack(pady=15)
        tk.Label(janela, text="VITÓRIA!" if vitoria else "TEMPO ESGOTADO",
                 font=("Georgia", 22, "bold"), bg=COR_FUNDO, fg=cor).pack()

        tk.Label(janela, text=texto, font=FONTE_NORMAL,
                 bg=COR_FUNDO, fg=COR_TEXTO, justify="center",
                 wraplength=460).pack(pady=20, padx=20)

        tk.Button(janela, text="🔄 JOGAR NOVAMENTE",
                  command=lambda: (janela.destroy(), self.reiniciar_jogo()),
                  bg=COR_DOURADO, fg=COR_FUNDO, font=FONTE_SUB,
                  bd=0, padx=20, pady=10, cursor="hand2").pack(pady=5)
        tk.Button(janela, text="❌ SAIR",
                  command=lambda: (janela.destroy(), self.root.quit()),
                  bg="#5a3a2a", fg=COR_TEXTO, font=FONTE_SUB,
                  bd=0, padx=20, pady=10, cursor="hand2").pack(pady=5)

    # ========================================================
    #  SISTEMA DE DICAS
    # ========================================================
    def mostrar_dica(self):
        if not self._verificar_inicio():
            return

        if not self.chave_encontrada:
            dica = "🔑 Observe atentamente os móveis da sala. A gaveta parece... pesada."
        elif not self.enigma_resolvido:
            dica = "📄 Lembre-se da ordem das operações matemáticas (multiplicação antes da soma)."
        elif not all(self.pistas.values()):
            dica = "🔢 Os quatro números estão escondidos em diferentes lugares: livro, quadro, armário e enigma."
        elif not self.cofre_aberto:
            dica = "🔐 Reúna as pistas numéricas na ordem em que foram descobertas: livro → quadro → armário → enigma."
        elif not self.bilhete_obtido:
            dica = "📜 Leia o bilhete dentro do cofre — ele indica onde está a saída."
        elif not self.saida_encontrada:
            dica = "🖼 O bilhete disse para procurar atrás do quadro antigo."
        else:
            dica = "🚪 Use a chave que você encontrou para abrir a porta secreta!"

        self.dicas_usadas += 1
        self.pontuacao = max(0, self.pontuacao - 20)
        self._atualizar_hud()
        self._log(f"💡 Dica usada (-20 pontos): {dica}")
        messagebox.showinfo("💡 Dica (-20 pontos)", dica)

    # ========================================================
    #  REINICIAR
    # ========================================================
    def reiniciar_jogo(self):
        self._parar_timer()

        # Reset de estado
        self.tempo_restante = TEMPO_TOTAL
        self.pontuacao = 0
        self.tentativas_enigma = 0
        self.tentativas_senha = 0
        self.dicas_usadas = 0
        self.iniciado = False
        self.terminou = False
        self.chave_encontrada = False
        self.enigma_resolvido = False
        self.pistas = {"2": False, "5": False, "8": False, "1": False}
        self.cofre_aberto = False
        self.bilhete_obtido = False
        self.saida_encontrada = False
        self.jogador_escapou = False
        self.inventario = []
        self.investigados = set()

        # UI
        self.lst_inventario.delete(0, "end")
        self.txt_log.delete("1.0", "end")
        self.btn_iniciar.config(state="normal", text="▶ INICIAR")
        self._atualizar_hud()
        self._log("🔄 Jogo reiniciado. Clique em INICIAR para jogar novamente.")


# ============================================================
#  MAIN
# ============================================================
def main():
    root = tk.Tk()
    app = SalaSecreta(root)
    root.mainloop()


if __name__ == "__main__":
    main()
