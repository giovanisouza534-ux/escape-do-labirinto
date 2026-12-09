import os
import pygame
import elementos

portal_frames = []
portal_carregado = False
monitor_sprite = None
monitor_carregado = False


def configurar(dados):
    for nome, valor in dados.items():
        if not nome.startswith("__"):
            globals()[nome] = valor


def carregar_portal():
    global portal_frames, portal_carregado

    if portal_carregado:
        return

    portal_carregado = True

    caminho = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "assets", "final", "portal_spritesheet.png"
    )

    try:
        imagem = pygame.image.load(caminho).convert_alpha()

        for i in range(6):
            quadro = pygame.Surface((16, 16), pygame.SRCALPHA)
            quadro.blit(imagem, (0, 0), (i * 16, 0, 16, 16))
            portal_frames.append(
                pygame.transform.scale(quadro, (64, 64))
            )

    except (pygame.error, OSError):
        portal_frames = []


def carregar_monitor():
    global monitor_sprite, monitor_carregado

    if monitor_carregado:
        return

    monitor_carregado = True

    caminho = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "assets", "laboratorio", "computer_screen_large.png"
    )

    try:
        imagem = pygame.image.load(caminho).convert()
        monitor_sprite = pygame.transform.scale(imagem, (76, 60))

    except (pygame.error, OSError):
        monitor_sprite = None


def desenhar_portal():
    carregar_portal()

    if not portal_frames:
        return

    quadro = (pygame.time.get_ticks() // 130) % len(portal_frames)
    tela.blit(portal_frames[quadro], (368, 227))


def desenhar_monitor():
    carregar_monitor()

    x = 356
    y = 67

    pygame.draw.rect(tela, (8, 12, 20), (x, y, 88, 70))
    pygame.draw.rect(tela, (75, 100, 120), (x, y, 88, 70), 3)
    pygame.draw.rect(tela, (35, 48, 62), (x + 4, y + 4, 80, 62), 2)

    if monitor_sprite:
        tela.blit(monitor_sprite, (x + 6, y + 5))

    pygame.draw.circle(tela, VERDE_ALIEN, (x + 80, y + 62), 2)
    pygame.draw.line(
        tela, (100, 130, 150),
        (x + 20, y + 70), (x + 68, y + 70), 2
    )


def desenhar_piso(cor_base, cor_linha, cor_detalhe):
    pygame.draw.rect(tela, cor_base, (40, 130, 720, 210))

    for x in range(40, 760, 40):
        pygame.draw.line(tela, cor_linha, (x, 130), (x, 340), 1)

    for y in range(130, 341, 35):
        pygame.draw.line(tela, cor_linha, (40, y), (760, y), 1)

    for x, y in [
        (75, 155), (210, 185), (360, 155), (530, 205),
        (690, 165), (125, 310), (310, 300), (480, 320),
        (650, 290)
    ]:
        pygame.draw.rect(tela, cor_detalhe, (x, y, 3, 3))
        pygame.draw.rect(tela, cor_detalhe, (x + 8, y + 5, 2, 2))


def desenhar_estrutura(cor_parede):
    pygame.draw.rect(tela, PRETO, (0, 65, 800, 340))
    pygame.draw.rect(tela, cor_parede, (0, 70, 800, 60))
    pygame.draw.rect(tela, cor_parede, (0, 340, 800, 60))
    pygame.draw.rect(tela, cor_parede, (0, 70, 40, 330))
    pygame.draw.rect(tela, cor_parede, (760, 70, 40, 150))
    pygame.draw.rect(tela, cor_parede, (760, 290, 40, 110))

    pygame.draw.line(tela, CINZA, (0, 130), (800, 130), 3)
    pygame.draw.line(tela, CINZA, (0, 340), (800, 340), 3)

    pygame.draw.line(tela, (100, 105, 120), (40, 74), (760, 74), 2)
    pygame.draw.line(tela, (20, 22, 30), (40, 396), (760, 396), 2)


def desenhar_luzes_teto():
    for x in (160, 350, 540, 700):
        pygame.draw.rect(tela, (25, 28, 38), (x - 22, 82, 44, 9))
        pygame.draw.rect(tela, (85, 95, 115), (x - 19, 84, 38, 5))
        pygame.draw.line(
            tela, (120, 175, 195),
            (x - 13, 86), (x + 13, 86), 2
        )


def desenhar_detalhes_parede(cor):
    for x in (85, 275, 475, 675):
        pygame.draw.rect(tela, (12, 17, 27), (x, 96, 55, 23))
        pygame.draw.rect(tela, cor, (x + 3, 99, 49, 17), 1)
        pygame.draw.line(
            tela, cor, (x + 8, 105), (x + 46, 105), 1
        )

    pygame.draw.line(tela, cor, (45, 125), (65, 111), 2)
    pygame.draw.line(tela, cor, (65, 111), (75, 123), 1)
    pygame.draw.line(tela, cor, (725, 124), (740, 110), 2)


def desenhar_detalhes_piso(cor):
    for x, y in [
        (100, 230), (180, 320), (285, 255),
        (400, 315), (515, 245), (690, 325)
    ]:
        pygame.draw.line(tela, cor, (x, y), (x + 12, y + 5), 1)
        pygame.draw.line(tela, cor, (x + 12, y + 5), (x + 18, y - 2), 1)

    for x, y in [(155, 270), (340, 225), (570, 310), (720, 220)]:
        pygame.draw.rect(tela, (12, 17, 25), (x, y, 9, 5))
        pygame.draw.rect(tela, cor, (x + 2, y + 1, 5, 2))


def desenhar_contaminacao(x, y, tamanho):
    pygame.draw.circle(tela, (12, 55, 42), (x, y), tamanho)
    pygame.draw.circle(tela, (20, 100, 60), (x, y), tamanho - 4)
    pygame.draw.circle(tela, VERDE_ALIEN, (x - 3, y - 3), 3)

    pygame.draw.line(
        tela, (40, 150, 80),
        (x, y), (x + tamanho + 5, y - tamanho), 2
    )


def desenhar_faixa_perigo(x, y, largura):
    pygame.draw.rect(tela, (30, 30, 35), (x, y, largura, 8))

    for pos in range(x, x + largura, 16):
        pygame.draw.polygon(
            tela, (220, 155, 45),
            [(pos, y), (pos + 8, y), (pos, y + 8)]
        )


def _desenhar_saida_ambiente(porta, cor):
    pygame.draw.rect(tela, PRETO, porta)
    pygame.draw.rect(tela, (65, 75, 90), porta.inflate(-2, -2))
    pygame.draw.rect(tela, cor, porta.inflate(-7, -7))
    pygame.draw.rect(tela, (15, 25, 35), porta.inflate(-14, -14))
    pygame.draw.circle(tela, AMARELO, (753, 255), 4)
    pygame.draw.circle(tela, (255, 240, 170), (752, 254), 1)


def desenhar_bloco_salas():
    tela.fill((13, 18, 29))

    desenhar_piso((43, 49, 63), (58, 66, 82), (90, 100, 115))
    desenhar_estrutura((27, 32, 45))
    desenhar_luzes_teto()
    desenhar_detalhes_parede((55, 75, 95))
    desenhar_detalhes_piso((75, 85, 100))

    for x in range(50, 760, 100):
        pygame.draw.rect(tela, (18, 23, 34), (x, 72, 2, 55))
        pygame.draw.line(tela, (80, 88, 105), (x + 4, 130), (x + 4, 340), 1)

    for x, y in [(115, 205), (345, 285), (585, 205)]:
        desenhar_contaminacao(x, y, 15)

    desenhar_faixa_perigo(275, 335, 90)

    elementos.desenhar_portas_salas()

    for x, y in [
        (240, 78), (430, 78), (620, 78),
        (240, 390), (560, 390)
    ]:
        elementos.desenhar_luz_emergencia(x, y)

    elementos.desenhar_detalhes_corredor()
    _desenhar_saida_ambiente(porta_fase2, VERDE)

    pygame.draw.rect(tela, (12, 18, 30), (260, 24, 280, 36))
    pygame.draw.rect(tela, (65, 85, 110), (260, 24, 280, 36), 1)

    titulo = fonte.render("BLOCO DE SALAS", True, BRANCO)
    tela.blit(titulo, titulo.get_rect(center=(400, 43)))

    aviso = fonte_pequena.render(
        "EMERGENCIA - EVACUACAO IMEDIATA",
        True, (255, 125, 125)
    )
    tela.blit(aviso, aviso.get_rect(center=(400, 370)))

    texto_saida = fonte_pequena.render("SAIDA", True, BRANCO)
    tela.blit(texto_saida, (710, 195))


def desenhar_pendrive():
    if not pendrive_coletado:
        pygame.draw.ellipse(tela, (8, 12, 22), (619, 239, 24, 7))
        pygame.draw.rect(tela, PRETO, (622, 232, 21, 13))
        pygame.draw.rect(tela, (15, 45, 75), (623, 233, 16, 10))
        pygame.draw.rect(tela, (25, 100, 160), (624, 234, 12, 7))
        pygame.draw.rect(tela, AZUL, (626, 235, 7, 5))
        pygame.draw.rect(tela, AMARELO, (638, 234, 4, 7))
        pygame.draw.line(tela, (150, 215, 255), (625, 235), (632, 235), 1)


def desenhar_biblioteca():
    tela.fill((14, 12, 24))

    desenhar_piso((60, 47, 46), (78, 62, 60), (120, 85, 65))
    desenhar_estrutura((27, 23, 36))
    desenhar_detalhes_parede((70, 48, 55))
    desenhar_detalhes_piso((105, 75, 65))

    pygame.draw.rect(tela, (48, 35, 30), (40, 130, 720, 210), 3)

    for x in range(50, 760, 50):
        pygame.draw.line(tela, (55, 45, 43), (x, 130), (x, 340), 2)

    for x in (150, 300, 450, 600):
        elementos.desenhar_estante(x, 170)

    pygame.draw.rect(tela, PRETO, (80, 280, 65, 35))
    pygame.draw.rect(tela, (75, 45, 30), (84, 284, 57, 27))
    pygame.draw.rect(tela, (180, 40, 45), (95, 270, 25, 12))
    pygame.draw.line(tela, BRANCO, (107, 270), (107, 282), 2)

    pygame.draw.rect(tela, (20, 22, 32), (500, 285, 45, 30))
    pygame.draw.rect(tela, (30, 65, 85), (504, 289, 37, 20))
    pygame.draw.rect(tela, CINZA, (520, 315, 6, 8))

    pygame.draw.rect(tela, (15, 25, 40), (506, 293, 33, 12))

    texto_pc = fonte_pequena.render("ATENCAO", True, VERMELHO)
    texto_pc = pygame.transform.scale(texto_pc, (31, 8))
    tela.blit(texto_pc, (507, 295))

    pygame.draw.rect(tela, (45, 40, 38), (225, 290, 25, 20))
    pygame.draw.rect(tela, BRANCO, (230, 295, 18, 13))
    pygame.draw.rect(tela, (45, 40, 38), (385, 285, 27, 22))
    pygame.draw.rect(tela, BRANCO, (390, 290, 20, 15))

    pygame.draw.circle(tela, (25, 85, 40), (570, 305), 11)
    pygame.draw.circle(tela, VERDE_ALIEN, (570, 303), 8)
    pygame.draw.circle(tela, (160, 235, 110), (567, 300), 3)

    for x, y in [(240, 78), (430, 78), (620, 78)]:
        elementos.desenhar_luz_emergencia(x, y)

    for x, y in [(190, 245), (355, 315), (625, 230)]:
        pygame.draw.rect(tela, (70, 45, 38), (x, y, 18, 5))
        pygame.draw.rect(tela, (145, 105, 75), (x + 2, y + 1, 13, 2))

    pygame.draw.line(tela, (100, 65, 60), (165, 340), (205, 320), 2)
    pygame.draw.line(tela, (100, 65, 60), (205, 320), (225, 340), 2)

    _desenhar_saida_ambiente(porta_fase3, VERDE)
    desenhar_pendrive()

    titulo = fonte.render("BIBLIOTECA DA UFMA", True, BRANCO)
    tela.blit(titulo, titulo.get_rect(center=(400, 43)))

    aviso = fonte_pequena.render(
        "ARQUIVOS IMPORTANTES FORAM DEIXADOS PARA TRAS",
        True, (255, 170, 120)
    )
    tela.blit(aviso, aviso.get_rect(center=(400, 370)))


def desenhar_laboratorio():
    tela.fill((10, 18, 29))

    desenhar_piso((35, 49, 59), (48, 68, 82), (65, 100, 115))
    desenhar_estrutura((19, 29, 41))
    desenhar_detalhes_parede((45, 90, 110))
    desenhar_detalhes_piso((55, 100, 110))

    pygame.draw.rect(tela, (35, 65, 75), (40, 130, 720, 210), 2)

    for x in range(50, 760, 50):
        pygame.draw.line(tela, (38, 57, 70), (x, 130), (x, 340), 1)

    for x in (150, 350, 550):
        pygame.draw.rect(tela, PRETO, (x - 3, 167, 106, 51))
        pygame.draw.rect(tela, (65, 90, 105), (x, 170, 100, 45))
        pygame.draw.rect(tela, (100, 130, 140), (x + 5, 175, 90, 35))
        pygame.draw.rect(tela, (25, 55, 65), (x + 9, 179, 82, 27))
        pygame.draw.circle(tela, VERDE_ALIEN, (x + 50, 192), 8)
        pygame.draw.circle(tela, (155, 235, 115), (x + 47, 189), 3)
        pygame.draw.line(
            tela, (150, 190, 200),
            (x + 7, 212), (x + 92, 212), 1
        )

    desenhar_monitor()

    pygame.draw.rect(tela, (20, 30, 42), (220, 310, 120, 8))
    pygame.draw.rect(tela, (65, 90, 105), (230, 300, 100, 10))
    pygame.draw.rect(tela, (35, 65, 80), (235, 302, 90, 5))

    # Equipamento deslocado para liberar a patrulha
    pygame.draw.rect(tela, PRETO, (560, 270, 55, 45))
    pygame.draw.rect(tela, (30, 65, 65), (565, 275, 45, 30))
    pygame.draw.rect(tela, VERDE_ALIEN, (568, 278, 39, 25))
    pygame.draw.circle(tela, (180, 255, 125), (587, 289), 5)
    pygame.draw.line(tela, (100, 220, 150), (587, 270), (587, 260), 2)

    pygame.draw.rect(tela, PRETO, (620, 250, 65, 75))
    pygame.draw.rect(tela, (20, 65, 80), (626, 256, 53, 63))
    pygame.draw.rect(tela, (35, 105, 120), (630, 260, 45, 55))
    pygame.draw.circle(tela, (20, 100, 75), (652, 286), 20)
    pygame.draw.circle(tela, VERDE_ALIEN, (652, 286), 15)
    pygame.draw.circle(tela, (160, 245, 115), (646, 281), 5)
    pygame.draw.circle(tela, (160, 245, 115), (658, 281), 5)

    pygame.draw.line(tela, (65, 125, 145), (652, 250), (652, 240), 3)
    pygame.draw.circle(tela, AZUL, (652, 239), 4)

    for x, y in [(240, 78), (620, 78)]:
        elementos.desenhar_luz_emergencia(x, y)

    desenhar_faixa_perigo(110, 335, 100)
    desenhar_faixa_perigo(550, 335, 100)

    pygame.draw.line(tela, (35, 120, 100), (350, 220), (385, 245), 2)
    pygame.draw.line(tela, (35, 120, 100), (385, 245), (410, 220), 2)
    pygame.draw.circle(tela, VERDE_ALIEN, (385, 245), 4)

    cor_saida = VERDE if cartao_coletado else VERMELHO
    _desenhar_saida_ambiente(porta_fase4, cor_saida)

    if not cartao_coletado:
        pygame.draw.ellipse(tela, (15, 25, 40), (674, 314, 35, 9))
        pygame.draw.rect(tela, PRETO, (680, 300, 25, 18))
        pygame.draw.rect(tela, (20, 75, 125), (680, 302, 19, 14))
        pygame.draw.rect(tela, AZUL, (682, 304, 14, 9))
        pygame.draw.rect(tela, AMARELO, (699, 304, 6, 8))

    titulo = fonte.render("LABORATORIO DA UFMA", True, BRANCO)
    tela.blit(titulo, titulo.get_rect(center=(400, 43)))

    aviso = fonte_pequena.render(
        "ACESSO RESTRITO - CARTAO NECESSARIO",
        True, (255, 130, 100)
    )
    tela.blit(aviso, aviso.get_rect(center=(400, 370)))


def desenhar_masmorra():
    tela.fill((5, 8, 17))

    # Piso metálico escuro
    pygame.draw.rect(tela, (13, 20, 31), (40, 130, 720, 210))

    for x in range(40, 761, 40):
        pygame.draw.line(
            tela, (27, 39, 53),
            (x, 130), (x, 340), 1
        )

    for y in range(130, 341, 35):
        pygame.draw.line(
            tela, (27, 39, 53),
            (40, y), (760, y), 1
        )

    # Estrutura e paredes
    desenhar_estrutura((12, 18, 30))
    desenhar_detalhes_parede((35, 85, 70))

    # Tubulações nas paredes
    pygame.draw.rect(tela, (22, 39, 43), (45, 145, 710, 7))
    pygame.draw.rect(tela, (65, 110, 95), (45, 145, 710, 2))

    pygame.draw.rect(tela, (22, 39, 43), (45, 322, 710, 7))
    pygame.draw.rect(tela, (65, 110, 95), (45, 322, 710, 2))

    for x in (120, 290, 480, 670):
        pygame.draw.rect(
            tela, (35, 65, 62),
            (x, 145, 9, 18)
        )
        pygame.draw.rect(
            tela, (75, 145, 105),
            (x + 2, 149, 5, 10)
        )

    # Rachaduras no piso
    rachaduras = [
        [(75, 220), (92, 230), (86, 244)],
        [(185, 290), (205, 280), (218, 292)],
        [(365, 175), (380, 190), (372, 204)],
        [(510, 300), (530, 287), (545, 300)],
        [(710, 215), (695, 230), (705, 245)]
    ]

    for pontos in rachaduras:
        pygame.draw.lines(
            tela, (55, 68, 72),
            False, pontos, 2
        )
        pygame.draw.lines(
            tela, (25, 35, 40),
            False, [(p[0] + 2, p[1] + 2) for p in pontos], 1
        )

    # Cápsulas de contenção
    for x, y in [(270, 170), (450, 260)]:
        pygame.draw.rect(
            tela, (3, 8, 15),
            (x - 7, y - 7, 59, 81)
        )

        pygame.draw.rect(
            tela, (35, 55, 65),
            (x - 3, y - 3, 51, 73)
        )

        pygame.draw.rect(
            tela, (20, 65, 75),
            (x, y, 45, 65)
        )

        pygame.draw.rect(
            tela, (65, 120, 125),
            (x + 5, y + 5, 35, 55), 2
        )

        pygame.draw.rect(
            tela, (15, 40, 45),
            (x + 9, y + 9, 27, 47)
        )

        pygame.draw.ellipse(
            tela, (25, 115, 75),
            (x + 9, y + 14, 27, 36)
        )

        pygame.draw.circle(
            tela, VERDE_ALIEN,
            (x + 22, y + 32), 10
        )

        pygame.draw.circle(
            tela, (180, 255, 125),
            (x + 18, y + 28), 4
        )

        pygame.draw.line(
            tela, (100, 220, 150),
            (x + 5, y + 10), (x + 40, y + 10), 2
        )

        pygame.draw.circle(
            tela, (255, 75, 65),
            (x + 5, y + 60), 3
        )

    # Cristais alienígenas
    for x, y in [(100, 180), (300, 300), (470, 145), (700, 180)]:
        pygame.draw.polygon(
            tela, (20, 65, 55),
            [
                (x, y - 19),
                (x + 15, y),
                (x, y + 19),
                (x - 15, y)
            ]
        )

        pygame.draw.polygon(
            tela, VERDE_ALIEN,
            [
                (x, y - 12),
                (x + 9, y),
                (x, y + 12),
                (x - 9, y)
            ]
        )

        pygame.draw.circle(
            tela, (190, 255, 125),
            (x, y), 3
        )

    # Contaminação espalhada
    for x, y in [
        (130, 260), (240, 210),
        (560, 180), (720, 300)
    ]:
        desenhar_contaminacao(x, y, 13)

    # Cabos no piso
    pygame.draw.line(
        tela, (75, 35, 50),
        (80, 320), (180, 280), 4
    )

    pygame.draw.line(
        tela, (145, 45, 65),
        (80, 320), (180, 280), 1
    )

    pygame.draw.line(
        tela, (75, 35, 50),
        (440, 320), (550, 290), 4
    )

    pygame.draw.line(
        tela, (145, 45, 65),
        (440, 320), (550, 290), 1
    )

    # Núcleo alienígena
    pygame.draw.rect(tela, (2, 7, 12), (610, 230, 70, 90))
    pygame.draw.rect(tela, (35, 65, 65), (610, 230, 70, 90), 3)
    pygame.draw.rect(tela, (20, 55, 55), (616, 236, 58, 78))
    pygame.draw.rect(tela, (35, 105, 80), (621, 241, 48, 68))

    pygame.draw.circle(tela, (15, 65, 45), (645, 275), 27)
    pygame.draw.circle(tela, (35, 145, 65), (645, 275), 21)
    pygame.draw.circle(tela, VERDE_ALIEN, (645, 275), 15)
    pygame.draw.circle(tela, (190, 255, 110), (645, 275), 7)
    pygame.draw.circle(tela, BRANCO, (642, 272), 3)

    pygame.draw.line(tela, (85, 220, 100), (645, 245), (645, 235), 3)
    pygame.draw.line(tela, (85, 220, 100), (620, 275), (610, 275), 3)
    pygame.draw.line(tela, (85, 220, 100), (670, 275), (680, 275), 3)

    if nucleo_desativado:
        pygame.draw.line(tela, BRANCO, (625, 255), (665, 295), 4)
        pygame.draw.line(tela, BRANCO, (665, 255), (625, 295), 4)
        pygame.draw.circle(tela, (100, 110, 120), (645, 275), 10)

    # Portal de saída
    desenhar_portal()

    # Luzes de emergência
    for x, y in [(240, 78), (430, 78), (620, 78)]:
        elementos.desenhar_luz_emergencia(x, y)

    cor_saida = VERDE if nucleo_desativado else VERMELHO
    _desenhar_saida_ambiente(porta_fase5, cor_saida)

    titulo = fonte.render("MASMORRA ALIENIGENA", True, BRANCO)
    tela.blit(titulo, titulo.get_rect(center=(400, 43)))