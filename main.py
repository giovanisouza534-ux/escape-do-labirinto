import os
import pygame
import jogador
import cenario
import fases
import elementos
import ambientes
import inimigos
import audio
import npc

pygame.mixer.pre_init(44100, -16, 2, 1024)
pygame.init()
audio.inicializar()

LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Escape da UFMA")

CAMINHO_FONTE = os.path.join("assets", "fonts", "PressStart2P-Regular.ttf")

def criar_fonte(tamanho):
    try:
        return pygame.font.Font(CAMINHO_FONTE, tamanho)
    except (pygame.error, FileNotFoundError):
        return pygame.font.SysFont("Arial", tamanho, bold=True)

fonte = criar_fonte(12)
fonte_pequena = criar_fonte(8)
fonte_botao = criar_fonte(10)
fonte_final = criar_fonte(20)
fonte_final_sub = criar_fonte(11)
fonte_creditos = criar_fonte(6)

PRETO = (15, 18, 20)
BRANCO = (240, 240, 240)
VERDE = (35, 230, 85)
GRAMADO = (43, 91, 48)
GRAMADO_CLARO = (53, 105, 55)
CINZA = (100, 105, 110)
CONCRETO = (125, 125, 120)
PAREDE = (100, 105, 115)
TELHADO = (48, 53, 65)
JANELA = (70, 160, 190)
MARROM = (100, 65, 40)
AMARELO = (240, 205, 90)
AZUL = (40, 115, 210)
LARANJA = (210, 115, 35)
PAREDE_ESCURO = (38, 40, 48)
PISO_ESCURO = (100, 103, 108)
VERMELHO = (210, 35, 40)
VERDE_ALIEN = (80, 190, 75)

jogador_x = 375
jogador_y = 350
tamanho_jogador = 30
velocidade = 5

fase_atual = 1
estado_jogo = "inicio"
inicio_invasao = 0
pausado = False
alerta_inimigo_ate = 0

botao_cima = pygame.Rect(95, 445, 55, 45)
botao_esquerda = pygame.Rect(35, 495, 55, 45)
botao_baixo = pygame.Rect(95, 495, 55, 45)
botao_direita = pygame.Rect(155, 495, 55, 45)
botao_a = pygame.Rect(620, 465, 65, 65)
botao_b = pygame.Rect(710, 465, 65, 65)
botao_pause = pygame.Rect(750, 15, 35, 35)

botao_reiniciar = pygame.Rect(270, 425, 260, 58)
botao_continuar = pygame.Rect(275, 270, 250, 55)
botao_reiniciar_pause = pygame.Rect(275, 340, 250, 55)
botao_menu_inicial = pygame.Rect(275, 410, 250, 55)

acao_a = False
acao_b = False

chave_rect = pygame.Rect(62, 126, 24, 12)
porta_rect = pygame.Rect(750, 345, 40, 55)
porta_fase2 = pygame.Rect(745, 220, 35, 70)
porta_fase3 = pygame.Rect(745, 220, 35, 70)
porta_fase4 = pygame.Rect(745, 220, 35, 70)
porta_fase5 = pygame.Rect(745, 220, 35, 70)

pendrive_rect = pygame.Rect(622, 232, 21, 13)
cartao_rect = pygame.Rect(680, 300, 25, 18)
nucleo_rect = pygame.Rect(620, 245, 50, 60)

chave_coletada = False
pendrive_coletado = False
cartao_coletado = False
nucleo_desativado = False
fase_concluida = False

obstaculos_por_fase = fases.criar_obstaculos()
inimigos.inicializar()
npc.inicializar()

texto_alerta_inimigo = fonte.render("VOCE FOI DETECTADO! ESCONDA-SE!", True, VERMELHO)

cenario.configurar(globals())
elementos.configurar(globals())

jogando = True
relogio = pygame.time.Clock()


def desenhar_jogador():
    jogador.desenhar_jogador(tela, jogador_x, jogador_y, tamanho_jogador, PRETO, VERDE, BRANCO)


def movimentar_jogador():
    global jogador_x, jogador_y
    jogador_x, jogador_y = jogador.movimentar_jogador(
        jogador_x, jogador_y, tamanho_jogador, velocidade,
        fase_atual, LARGURA, obstaculos_por_fase,
        botao_cima, botao_esquerda, botao_baixo, botao_direita
    )


def jogador_perto(retangulo):
    return jogador.jogador_perto(jogador_x, jogador_y, tamanho_jogador, retangulo)


def desenhar_chave():
    if chave_coletada:
        return

    pygame.draw.ellipse(tela, (8, 10, 12), (63, 136, 24, 5))
    pygame.draw.circle(tela, (95, 65, 20), (68, 132), 5)
    pygame.draw.circle(tela, (225, 180, 65), (68, 132), 4)
    pygame.draw.circle(tela, (55, 43, 25), (68, 132), 2)
    pygame.draw.rect(tela, (225, 180, 65), (71, 131, 13, 3))
    pygame.draw.rect(tela, (175, 125, 40), (79, 132, 2, 4))
    pygame.draw.rect(tela, (175, 125, 40), (83, 131, 2, 4))
    pygame.draw.circle(tela, (255, 225, 130), (67, 130), 1)
    pygame.draw.circle(tela, (20, 85, 40), (108, 132), 23)
    pygame.draw.circle(tela, (35, 115, 50), (102, 127), 15)
    pygame.draw.circle(tela, (45, 130, 55), (117, 125), 13)
    pygame.draw.circle(tela, (55, 145, 65), (108, 117), 12)


def desenhar_saida():
    cor_porta = VERDE if chave_coletada else MARROM
    pygame.draw.rect(tela, PRETO, porta_rect)
    pygame.draw.rect(tela, cor_porta, porta_rect.inflate(-6, -6))
    pygame.draw.circle(tela, AMARELO, (779, 372), 3)
    texto = fonte_pequena.render("SAIDA", True, BRANCO)
    tela.blit(texto, (745, 405))


def desenhar_objetivo_biblioteca():
    mensagem = "PENDRIVE ENCONTRADO! VA ATE A SAIDA." if pendrive_coletado else "OBJETIVO: PROCURE O PENDRIVE NAS ESTANTES."
    texto = fonte_pequena.render(mensagem, True, BRANCO)
    tela.blit(texto, (250, 435))

    if not pendrive_coletado and jogador_perto(pendrive_rect):
        aviso = fonte_pequena.render("APERTE A PARA COLETAR!", True, AMARELO)
        tela.blit(aviso, (320, 405))
    elif pendrive_coletado and jogador_perto(porta_fase3):
        aviso = fonte_pequena.render("APERTE B PARA SAIR!", True, AMARELO)
        tela.blit(aviso, (330, 405))


def desenhar_objetivo_laboratorio():
    mensagem = "CARTAO ENCONTRADO! VA ATE A SAIDA." if cartao_coletado else "OBJETIVO: ENCONTRE O CARTAO DE ACESSO."
    texto = fonte_pequena.render(mensagem, True, BRANCO)
    tela.blit(texto, (260, 435))

    if not cartao_coletado and jogador_perto(cartao_rect):
        aviso = fonte_pequena.render("APERTE A PARA COLETAR!", True, AMARELO)
        tela.blit(aviso, (320, 405))
    elif cartao_coletado and jogador_perto(porta_fase4):
        aviso = fonte_pequena.render("APERTE B PARA SAIR!", True, AMARELO)
        tela.blit(aviso, (330, 405))


def desenhar_objetivo_masmorra():
    mensagem = "NUCLEO DESATIVADO! ENCONTRE A SAIDA." if nucleo_desativado else "OBJETIVO: DESATIVE O NUCLEO ALIENIGENA."
    texto = fonte_pequena.render(mensagem, True, BRANCO)
    tela.blit(texto, (240, 435))

    if not nucleo_desativado and jogador_perto(nucleo_rect):
        aviso = fonte_pequena.render("APERTE A PARA DESATIVAR!", True, AMARELO)
        tela.blit(aviso, (320, 405))
    elif nucleo_desativado and jogador_perto(porta_fase5):
        aviso = fonte_pequena.render("APERTE B PARA ESCAPAR!", True, AMARELO)
        tela.blit(aviso, (330, 405))


def desenhar_objetivo():
    mensagem = "CHAVE ENCONTRADA! VA ATE A SAIDA." if chave_coletada else "OBJETIVO: ENCONTRE A CHAVE."
    texto = fonte_pequena.render(mensagem, True, BRANCO)
    tela.blit(texto, (270, 435))

    if not chave_coletada and jogador_perto(chave_rect):
        aviso = fonte_pequena.render("APERTE A PARA COLETAR!", True, AMARELO)
        tela.blit(aviso, (300, 405))
    elif chave_coletada and jogador_perto(porta_rect):
        aviso = fonte_pequena.render("APERTE B PARA SAIR!", True, AMARELO)
        tela.blit(aviso, (320, 405))


def desenhar_alerta_inimigo():
    if pygame.time.get_ticks() < alerta_inimigo_ate:
        fundo = pygame.Rect(180, 25, 440, 45)
        pygame.draw.rect(tela, PRETO, fundo)
        pygame.draw.rect(tela, VERMELHO, fundo, 2)
        tela.blit(texto_alerta_inimigo, texto_alerta_inimigo.get_rect(center=fundo.center))


def desenhar_botao_pause():
    mouse = pygame.mouse.get_pos()
    hover = botao_pause.collidepoint(mouse)
    cor_fundo = (20, 65, 95) if hover else (10, 25, 45)
    cor_borda = (100, 225, 255) if hover else AZUL
    pygame.draw.rect(tela, cor_fundo, botao_pause, border_radius=5)
    pygame.draw.rect(tela, cor_borda, botao_pause, 2, border_radius=5)
    pygame.draw.rect(tela, BRANCO, (760, 24, 5, 17))
    pygame.draw.rect(tela, BRANCO, (770, 24, 5, 17))


def desenhar_tela():
    if fase_atual == 1:
        cenario.desenhar_campus_invadido()
        desenhar_chave()
        desenhar_saida()
    elif fase_atual == 2:
        ambientes.desenhar_bloco_salas()
    elif fase_atual == 3:
        ambientes.desenhar_biblioteca()
        desenhar_objetivo_biblioteca()
    elif fase_atual == 4:
        ambientes.desenhar_laboratorio()
        desenhar_objetivo_laboratorio()
    elif fase_atual == 5:
        ambientes.desenhar_masmorra()
        desenhar_objetivo_masmorra()

    if fase_atual == 1:
        desenhar_objetivo()

    inimigos.desenhar(tela, fase_atual)
    npc.desenhar(tela, jogador_x, jogador_y, tamanho_jogador, fase_atual)
    desenhar_jogador()
    elementos.desenhar_controles()
    npc.desenhar_dialogo(tela)
    desenhar_alerta_inimigo()
    desenhar_botao_pause()


def desenhar_botao_menu(retangulo, texto, mouse):
    hover = retangulo.collidepoint(mouse)
    cor_fundo = (20, 105, 145) if hover else (12, 45, 75)
    cor_borda = (100, 225, 255) if hover else AZUL
    pygame.draw.rect(tela, cor_fundo, retangulo, border_radius=5)
    pygame.draw.rect(tela, cor_borda, retangulo, 2, border_radius=5)
    texto_renderizado = fonte_botao.render(texto, True, BRANCO)
    tela.blit(texto_renderizado, texto_renderizado.get_rect(center=retangulo.center))


def desenhar_pause():
    camada = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
    camada.fill((0, 0, 0, 190))
    tela.blit(camada, (0, 0))

    painel = pygame.Rect(180, 115, 440, 390)
    pygame.draw.rect(tela, (8, 16, 32), painel)
    pygame.draw.rect(tela, (35, 145, 195), painel, 3)
    pygame.draw.rect(tela, (15, 55, 85), painel.inflate(-14, -14), 1)

    titulo = fonte_final.render("JOGO PAUSADO", True, (95, 225, 255))
    tela.blit(titulo, titulo.get_rect(center=(400, 190)))
    subtitulo = fonte_pequena.render("ESCAPE DA UFMA", True, (170, 195, 215))
    tela.blit(subtitulo, subtitulo.get_rect(center=(400, 225)))

    mouse = pygame.mouse.get_pos()
    desenhar_botao_menu(botao_continuar, "CONTINUAR", mouse)
    desenhar_botao_menu(botao_reiniciar_pause, "REINICIAR FASE", mouse)
    desenhar_botao_menu(botao_menu_inicial, "MENU INICIAL", mouse)


def atualizar_acoes():
    global chave_coletada, pendrive_coletado, cartao_coletado
    global nucleo_desativado, fase_atual, jogador_x, jogador_y, fase_concluida

    if npc.dialogo_ativo:
        if acao_b:
            npc.avancar_dialogo()
        return

    if fase_atual == 1 and acao_a:
        if npc.jogador_perto(jogador_x, jogador_y, tamanho_jogador):
            npc.iniciar_dialogo()
            return

    if fase_atual == 3 and acao_a:
        if npc.jogador_perto_matheus(jogador_x, jogador_y, tamanho_jogador):
            npc.iniciar_dialogo_matheus()
            return

    if fase_atual == 1:
        if acao_a and not chave_coletada and jogador_perto(chave_rect):
            chave_coletada = True
            audio.tocar("impacto", 0.45)

        if acao_b and jogador_perto(porta_rect) and chave_coletada:
            audio.tocar("porta_abrindo", 0.55)
            fase_atual = 2
            jogador_x = 60
            jogador_y = 220

    elif fase_atual == 2:
        if acao_b and jogador_perto(porta_fase2):
            audio.tocar("porta_abrindo", 0.55)
            fase_atual = 3
            jogador_x = 60
            jogador_y = 220

    elif fase_atual == 3:
        if acao_a and not pendrive_coletado and jogador_perto(pendrive_rect):
            pendrive_coletado = True
            audio.tocar("computador", 0.4)

        if acao_b and jogador_perto(porta_fase3) and pendrive_coletado:
            audio.tocar("porta_abrindo", 0.55)
            fase_atual = 4
            jogador_x = 60
            jogador_y = 220

    elif fase_atual == 4:
        if acao_a and not cartao_coletado and jogador_perto(cartao_rect):
            cartao_coletado = True
            audio.tocar("computador", 0.4)

        if acao_b and jogador_perto(porta_fase4) and cartao_coletado:
            audio.tocar("porta_abrindo", 0.55)
            fase_atual = 5
            jogador_x = 60
            jogador_y = 220

    elif fase_atual == 5:
        if acao_a and not nucleo_desativado and jogador_perto(nucleo_rect):
            nucleo_desativado = True
            audio.tocar("alien", 0.6)
            audio.tocar("impacto", 0.4)

        if acao_b and jogador_perto(porta_fase5) and nucleo_desativado:
            audio.tocar("porta_abrindo", 0.6)
            fase_concluida = True
            audio.parar_musica()


def desenhar_vitoria():
    tela.fill((5, 8, 18))

    for y in range(0, ALTURA, 4):
        intensidade = 12 + int(8 * (y / ALTURA))
        pygame.draw.line(tela, (intensidade, intensidade + 4, intensidade + 15), (0, y), (LARGURA, y))

    for i in range(35):
        x = (i * 137 + 29) % LARGURA
        y = (i * 83 + 17) % ALTURA
        pygame.draw.circle(tela, (180, 180, 200), (x, y), 1)

    pygame.draw.rect(tela, (10, 18, 34), (65, 45, 670, 500))
    pygame.draw.rect(tela, (25, 105, 155), (65, 45, 670, 500), 3)
    pygame.draw.rect(tela, (15, 45, 75), (75, 55, 650, 480), 1)
    pygame.draw.line(tela, AZUL, (100, 100), (250, 100), 2)
    pygame.draw.line(tela, AZUL, (550, 100), (700, 100), 2)
    pygame.draw.line(tela, VERMELHO, (100, 390), (210, 390), 2)
    pygame.draw.line(tela, VERMELHO, (590, 390), (700, 390), 2)

    for x in (95, 705):
        pygame.draw.rect(tela, AZUL, (x - 4, 80, 8, 8))
        pygame.draw.rect(tela, VERMELHO, (x - 4, 405, 8, 8))

    titulo = fonte_final.render("MISSAO CONCLUIDA", True, (95, 235, 255))
    tela.blit(titulo, titulo.get_rect(center=(400, 145)))
    subtitulo = fonte_final_sub.render("ESCAPE DA UFMA", True, BRANCO)
    tela.blit(subtitulo, subtitulo.get_rect(center=(400, 195)))
    pygame.draw.rect(tela, (20, 65, 75), (180, 230, 440, 2))
    pygame.draw.rect(tela, (20, 65, 75), (180, 365, 440, 2))

    mensagem = fonte.render("SOPHIA CONSEGUIU ESCAPAR!", True, VERDE)
    tela.blit(mensagem, mensagem.get_rect(center=(400, 270)))
    descricao = fonte_pequena.render("O NUCLEO ALIENIGENA FOI DESTRUIDO.", True, BRANCO)
    tela.blit(descricao, descricao.get_rect(center=(400, 305)))
    descricao2 = fonte_pequena.render("A UFMA ESTA LIVRE. A HUMANIDADE TEM UMA NOVA CHANCE.", True, (170, 190, 210))
    tela.blit(descricao2, descricao2.get_rect(center=(400, 335)))

    mouse = pygame.mouse.get_pos()
    hover = botao_reiniciar.collidepoint(mouse)
    cor_botao = (20, 105, 145) if hover else (12, 55, 85)
    cor_borda = (100, 225, 255) if hover else AZUL
    pygame.draw.rect(tela, cor_botao, botao_reiniciar)
    pygame.draw.rect(tela, cor_borda, botao_reiniciar, 3)

    texto_botao = fonte_botao.render("JOGAR NOVAMENTE", True, BRANCO)
    tela.blit(texto_botao, texto_botao.get_rect(center=botao_reiniciar.center))

    credito = fonte_creditos.render("ESCAPE DA UFMA | PROJETO EM PYTHON E PYGAME", True, (125, 155, 180))
    tela.blit(credito, credito.get_rect(center=(400, 515)))
    instrucao = fonte_pequena.render("CLIQUE NO BOTAO OU PRESSIONE R PARA RECOMECAR", True, (150, 185, 205))
    tela.blit(instrucao, instrucao.get_rect(center=(400, 555)))


def reiniciar_fase():
    global jogador_x, jogador_y, alerta_inimigo_ate
    global chave_coletada, pendrive_coletado, cartao_coletado
    global nucleo_desativado, fase_concluida, acao_a, acao_b
    global pausado, estado_jogo

    if fase_atual == 1:
        jogador_x = 375
        jogador_y = 350
        chave_coletada = False
    else:
        jogador_x = 60
        jogador_y = 220

    if fase_atual == 3:
        pendrive_coletado = False
    elif fase_atual == 4:
        cartao_coletado = False
    elif fase_atual == 5:
        nucleo_desativado = False

    alerta_inimigo_ate = 0
    fase_concluida = False
    acao_a = False
    acao_b = False
    pausado = False
    estado_jogo = "jogando"

    jogador.ultima_posicao = None
    jogador.esta_movendo = False
    jogador.quadro_atual = 0
    jogador.direcao_atual = "frente"
    jogador.animacao_atual = "idle"

    inimigos.inicializar()
    npc.inicializar()


def reiniciar_jogo():
    global jogador_x, jogador_y, fase_atual, estado_jogo
    global inicio_invasao, alerta_inimigo_ate
    global chave_coletada, pendrive_coletado, cartao_coletado
    global nucleo_desativado, fase_concluida, acao_a, acao_b, pausado

    jogador_x = 375
    jogador_y = 350
    fase_atual = 1
    estado_jogo = "inicio"
    inicio_invasao = 0
    alerta_inimigo_ate = 0
    pausado = False

    chave_coletada = False
    pendrive_coletado = False
    cartao_coletado = False
    nucleo_desativado = False
    fase_concluida = False
    acao_a = False
    acao_b = False

    jogador.ultima_posicao = None
    jogador.esta_movendo = False
    jogador.quadro_atual = 0
    jogador.direcao_atual = "frente"
    jogador.animacao_atual = "idle"

    cenario.inicio_invasao = 0

    inimigos.inicializar()
    npc.inicializar()
    audio.parar_musica()

    tela.fill(PRETO)
    cenario.desenhar_tela_inicial()
    pygame.display.flip()


while jogando:
    acao_a = False
    acao_b = False

    ambientes.configurar(globals())
    inimigos.configurar(globals())

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jogando = False

        if estado_jogo == "inicio":
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_e:
                estado_jogo = "invasao"
                inicio_invasao = pygame.time.get_ticks()
                cenario.inicio_invasao = inicio_invasao
                audio.tocar("impacto", 0.65)
                audio.tocar("motor", 0.25)

            if evento.type == pygame.MOUSEBUTTONDOWN and botao_a.collidepoint(evento.pos):
                estado_jogo = "invasao"
                inicio_invasao = pygame.time.get_ticks()
                cenario.inicio_invasao = inicio_invasao
                audio.tocar("impacto", 0.65)
                audio.tocar("motor", 0.25)

        elif estado_jogo == "jogando":
            if fase_concluida:
                if evento.type == pygame.MOUSEBUTTONDOWN and botao_reiniciar.collidepoint(evento.pos):
                    reiniciar_jogo()
                if evento.type == pygame.KEYDOWN and evento.key in (pygame.K_r, pygame.K_RETURN):
                    reiniciar_jogo()

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    pausado = not pausado
                elif not pausado and evento.key == pygame.K_a:
                    acao_a = True
                elif not pausado and evento.key == pygame.K_b:
                    acao_b = True

            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if pausado:
                    if botao_continuar.collidepoint(evento.pos):
                        pausado = False
                    elif botao_reiniciar_pause.collidepoint(evento.pos):
                        reiniciar_fase()
                    elif botao_menu_inicial.collidepoint(evento.pos):
                        reiniciar_jogo()
                else:
                    if botao_pause.collidepoint(evento.pos):
                        pausado = True
                    elif botao_a.collidepoint(evento.pos):
                        acao_a = True
                    elif botao_b.collidepoint(evento.pos):
                        acao_b = True

    if estado_jogo == "inicio":
        tela.fill(PRETO)
        cenario.desenhar_tela_inicial()

    elif estado_jogo == "invasao":
        tela.fill(PRETO)
        cenario.desenhar_invasao()
        tempo = pygame.time.get_ticks() - inicio_invasao

        if tempo >= 3500:
            estado_jogo = "jogando"
            tela.fill(PRETO)
            desenhar_tela()

    elif estado_jogo == "jogando":
        if fase_concluida:
            desenhar_vitoria()
        elif pausado:
            desenhar_tela()
            desenhar_pause()
        else:
            if not npc.dialogo_ativo:
                movimentar_jogador()

            npc.atualizar(jogador_x, jogador_y, tamanho_jogador)
            npc.atualizar_matheus(jogador_x, jogador_y, tamanho_jogador)

            inimigos.fase_atual = fase_atual
            foi_detectado = inimigos.atualizar()

            if foi_detectado:
                jogador_x = 60
                jogador_y = 220
                alerta_inimigo_ate = pygame.time.get_ticks() + 2200
                audio.tocar("alien", 0.5)

            atualizar_acoes()
            desenhar_tela()

            if fase_concluida:
                desenhar_vitoria()

    pygame.display.flip()
    relogio.tick(60)

audio.parar_musica()
pygame.quit()