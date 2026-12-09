import pygame

_campus_normal = None
_campus_invadido = None
_flash_azul = None
_flash_branco = None


def configurar(dados):
    global _campus_normal, _campus_invadido
    for nome, valor in dados.items():
        if not nome.startswith("__"):
            globals()[nome] = valor
    _campus_normal = None
    _campus_invadido = None


def _cen_luz(x, y, raio, cor, intensidade=35):
    camada = pygame.Surface((800, 420), pygame.SRCALPHA)
    for tamanho in range(raio, 0, -3):
        alpha = int(intensidade * (tamanho / raio) ** 2)
        pygame.draw.circle(camada, (*cor, alpha), (x, y), tamanho)
    tela.blit(camada, (0, 0))


def desenhar_gramado():
    tela.fill((12, 21, 29))
    pygame.draw.rect(tela, (17, 30, 37), (0, 0, 800, 420))
    pygame.draw.circle(tela, (65, 80, 95), (690, 58), 30)
    pygame.draw.circle(tela, (105, 120, 135), (690, 58), 25)
    pygame.draw.circle(tela, (65, 80, 95), (680, 48), 5)
    pygame.draw.circle(tela, (65, 80, 95), (700, 66), 4)

    for x, y, tamanho in [
        (80, 45, 2), (150, 30, 1), (270, 65, 2),
        (390, 35, 1), (520, 70, 2), (610, 25, 1),
        (750, 115, 2), (55, 220, 1), (720, 195, 1)
    ]:
        pygame.draw.circle(tela, (115, 145, 165), (x, y), tamanho)

    pygame.draw.rect(tela, (12, 32, 30), (0, 285, 800, 135))

    for x in range(10, 800, 45):
        for y in range(10, 420, 45):
            pygame.draw.circle(tela, (24, 48, 40), (x, y), 3)
            pygame.draw.circle(tela, (31, 62, 46), (x + 3, y + 2), 1)

    for x, y in [
        (40, 350), (140, 390), (260, 320), (500, 390),
        (620, 350), (760, 390), (90, 270), (700, 275)
    ]:
        pygame.draw.line(tela, (38, 70, 48), (x, y), (x - 5, y - 9), 2)
        pygame.draw.line(tela, (38, 70, 48), (x, y), (x + 5, y - 7), 2)


def desenhar_predio():
    pygame.draw.rect(tela, (5, 8, 14), (135, 43, 530, 218))
    pygame.draw.rect(tela, (125, 132, 137), (145, 48, 510, 207))
    pygame.draw.rect(tela, (205, 208, 205), (153, 53, 494, 194))
    pygame.draw.rect(tela, (225, 226, 218), (153, 53, 494, 18))
    pygame.draw.rect(tela, (165, 172, 174), (153, 71, 494, 5))
    pygame.draw.rect(tela, (185, 192, 193), (153, 76, 494, 43))
    pygame.draw.rect(tela, (225, 226, 218), (153, 119, 494, 5))
    pygame.draw.rect(tela, (190, 197, 197), (153, 124, 494, 40))
    pygame.draw.rect(tela, (225, 226, 218), (153, 164, 494, 5))
    pygame.draw.rect(tela, (185, 193, 193), (153, 169, 494, 40))
    pygame.draw.rect(tela, (225, 226, 218), (153, 209, 494, 5))
    pygame.draw.rect(tela, (165, 174, 175), (153, 214, 494, 34))
    pygame.draw.rect(tela, (105, 115, 120), (145, 246, 510, 9))
    pygame.draw.line(tela, (240, 240, 230), (153, 54), (647, 54), 2)
    pygame.draw.line(tela, (110, 120, 125), (145, 48), (145, 255), 3)
    pygame.draw.line(tela, (110, 120, 125), (655, 48), (655, 255), 3)

    for y in (82, 130, 175, 218):
        for x in range(170, 635, 45):
            if 295 <= x <= 390 and y >= 175:
                continue
            pygame.draw.rect(tela, (75, 87, 94), (x - 2, y - 2, 34, 25))
            pygame.draw.rect(tela, (25, 48, 62), (x, y, 30, 21))
            pygame.draw.rect(tela, (42, 80, 96), (x + 2, y + 2, 26, 17))
            pygame.draw.line(tela, (145, 170, 175), (x + 3, y + 3), (x + 24, y + 3), 1)
            pygame.draw.line(tela, (110, 135, 145), (x + 15, y), (x + 15, y + 21), 1)

    for y in (70, 118, 163, 208):
        pygame.draw.rect(tela, (125, 130, 132), (145, y, 510, 5))

    pygame.draw.rect(tela, (105, 35, 38), (285, 145, 112, 105))
    pygame.draw.rect(tela, (185, 45, 43), (294, 145, 94, 99))
    pygame.draw.rect(tela, (225, 65, 55), (300, 145, 82, 8))
    pygame.draw.rect(tela, (35, 43, 48), (307, 175, 68, 75))
    pygame.draw.rect(tela, (20, 35, 45), (312, 180, 58, 70))
    pygame.draw.rect(tela, (90, 135, 155), (318, 184, 22, 66))
    pygame.draw.rect(tela, (90, 135, 155), (344, 184, 22, 66))
    pygame.draw.line(tela, (160, 185, 190), (340, 184), (340, 248), 2)
    pygame.draw.rect(tela, (170, 35, 38), (285, 145, 112, 12))
    pygame.draw.rect(tela, (220, 55, 48), (295, 148, 92, 7))

    texto = fonte_pequena.render("UFMA", True, (245, 235, 220))
    tela.blit(texto, texto.get_rect(center=(341, 153)))

    texto_nome = fonte_pequena.render(
        "CENTRO PEDAGOGICO PAULO FREIRE",
        True, (255, 235, 220)
    )
    tela.blit(texto_nome, texto_nome.get_rect(center=(341, 166)))

    pygame.draw.rect(tela, (150, 35, 38), (150, 42, 82, 105))
    pygame.draw.ellipse(tela, (205, 55, 48), (150, 35, 82, 24))
    pygame.draw.rect(tela, (180, 42, 40), (158, 47, 66, 91))
    pygame.draw.ellipse(tela, (225, 65, 55), (158, 39, 66, 20))
    pygame.draw.ellipse(tela, (120, 30, 35), (150, 135, 82, 19))
    pygame.draw.line(tela, (240, 90, 70), (160, 51), (160, 130), 2)
    pygame.draw.rect(tela, (130, 140, 142), (155, 140, 72, 7))
    pygame.draw.rect(tela, (90, 100, 105), (155, 147, 72, 5))

    for x in (405, 435, 465):
        pygame.draw.rect(tela, (75, 85, 90), (x, 235, 12, 15))

    pygame.draw.rect(tela, (90, 100, 105), (145, 251, 510, 5))
    pygame.draw.line(tela, (215, 215, 205), (150, 249), (650, 249), 2)


def desenhar_calcadas():
    pygame.draw.rect(tela, (45, 54, 65), (170, 255, 450, 35))
    pygame.draw.rect(tela, (25, 34, 45), (170, 255, 450, 5))
    pygame.draw.rect(tela, (65, 75, 85), (170, 285, 450, 5))
    pygame.draw.rect(tela, (42, 50, 60), (365, 250, 60, 170))
    pygame.draw.rect(tela, (25, 32, 42), (365, 250, 60, 7))

    for x in range(180, 620, 40):
        pygame.draw.line(tela, (30, 39, 49), (x, 255), (x, 290), 2)
        pygame.draw.line(tela, (75, 85, 95), (x + 2, 258), (x + 2, 285), 1)

    for y in range(300, 420, 35):
        pygame.draw.line(tela, (28, 37, 48), (365, y), (425, y), 2)
        pygame.draw.line(tela, (75, 85, 95), (368, y + 2), (422, y + 2), 1)

    pygame.draw.line(tela, (85, 105, 120), (170, 290), (365, 290), 1)
    pygame.draw.line(tela, (85, 105, 120), (425, 290), (620, 290), 1)
    pygame.draw.polygon(tela, (20, 26, 34), [
        (310, 295), (335, 290), (345, 303), (325, 310)
    ])
    pygame.draw.line(tela, (100, 105, 110), (320, 296), (335, 303), 2)
    pygame.draw.line(tela, (100, 105, 110), (335, 303), (340, 297), 1)


def desenhar_arvore(x, y):
    pygame.draw.ellipse(tela, (5, 12, 14), (x - 12, y + 29, 40, 12))
    pygame.draw.rect(tela, (45, 31, 25), (x + 12, y + 15, 12, 25))
    pygame.draw.rect(tela, (75, 48, 31), (x + 15, y + 17, 5, 20))
    pygame.draw.line(tela, (55, 39, 29), (x + 18, y + 25), (x + 5, y + 9), 4)
    pygame.draw.line(tela, (55, 39, 29), (x + 18, y + 24), (x + 34, y + 7), 4)
    pygame.draw.circle(tela, (10, 38, 31), (x + 18, y + 12), 23)
    pygame.draw.circle(tela, (18, 65, 43), (x + 12, y + 7), 15)
    pygame.draw.circle(tela, (24, 82, 48), (x + 27, y + 5), 13)
    pygame.draw.circle(tela, (30, 95, 53), (x + 18, y - 3), 12)
    pygame.draw.circle(tela, (45, 115, 60), (x + 12, y + 3), 5)
    pygame.draw.circle(tela, (45, 115, 60), (x + 26, y + 8), 4)


def desenhar_poste(x, y):
    pygame.draw.ellipse(tela, (5, 9, 15), (x - 10, y + 10, 21, 7))
    pygame.draw.circle(tela, (15, 18, 20), (x, y + 15), 9)
    pygame.draw.line(tela, (35, 43, 55), (x, y + 10), (x, y - 10), 5)
    pygame.draw.line(tela, (100, 115, 130), (x - 1, y + 8), (x - 1, y - 9), 1)
    pygame.draw.rect(tela, (30, 40, 55), (x - 8, y - 17, 16, 9))
    pygame.draw.rect(tela, (85, 110, 130), (x - 6, y - 15, 12, 5))
    pygame.draw.circle(tela, (180, 215, 235), (x, y - 12), 4)


def _desenhar_campus_base():
    desenhar_gramado()
    desenhar_calcadas()
    desenhar_arvore(90, 120)
    desenhar_arvore(120, 320)
    desenhar_arvore(680, 130)
    desenhar_arvore(710, 320)
    desenhar_poste(280, 330)
    desenhar_poste(510, 330)
    desenhar_predio()
    pygame.draw.rect(tela, (12, 20, 29), (0, 410, 800, 10))


def _desenhar_detalhes_invasao():
    pygame.draw.ellipse(tela, (8, 18, 20), (135, 285, 95, 48))
    pygame.draw.ellipse(tela, (25, 40, 35), (145, 278, 72, 43))
    pygame.draw.circle(tela, (75, 78, 82), (180, 270), 25)
    pygame.draw.circle(tela, (65, 68, 75), (205, 280), 30)
    pygame.draw.circle(tela, (45, 55, 55), (165, 280), 19)
    pygame.draw.ellipse(tela, (5, 22, 18), (565, 280, 90, 65))
    pygame.draw.circle(tela, (75, 78, 82), (610, 260), 28)
    pygame.draw.circle(tela, (65, 68, 75), (630, 275), 24)
    pygame.draw.circle(tela, (40, 55, 45), (590, 280), 19)
    pygame.draw.circle(tela, (15, 55, 25), (300, 300), 18)
    pygame.draw.circle(tela, (80, 190, 75), (300, 300), 12)
    pygame.draw.circle(tela, (155, 245, 110), (297, 296), 4)
    pygame.draw.circle(tela, (15, 55, 25), (560, 340), 15)
    pygame.draw.circle(tela, (80, 190, 75), (560, 340), 9)
    pygame.draw.circle(tela, (155, 245, 110), (557, 337), 3)
    pygame.draw.line(tela, (210, 35, 40), (250, 290), (280, 320), 5)
    pygame.draw.line(tela, (210, 35, 40), (280, 290), (250, 320), 5)
    pygame.draw.line(tela, (80, 190, 75), (100, 20), (140, 70), 3)
    pygame.draw.line(tela, (80, 190, 75), (140, 70), (125, 100), 3)
    pygame.draw.line(tela, (80, 180, 65), (125, 100), (145, 115), 2)
    pygame.draw.polygon(tela, (12, 28, 20), [
        (50, 390), (75, 355), (95, 390), (110, 420), (35, 420)
    ])
    pygame.draw.line(tela, (80, 190, 75), (75, 355), (65, 385), 3)
    pygame.draw.line(tela, (80, 190, 75), (75, 355), (90, 390), 2)
    pygame.draw.polygon(tela, (12, 28, 20), [
        (720, 390), (745, 355), (765, 390), (780, 420), (700, 420)
    ])
    pygame.draw.line(tela, (80, 190, 75), (745, 355), (735, 385), 3)
    pygame.draw.line(tela, (80, 190, 75), (745, 355), (760, 390), 2)
    pygame.draw.rect(tela, (55, 20, 28), (190, 250, 410, 4))
    pygame.draw.line(tela, (160, 40, 45), (190, 250), (600, 250), 1)
    pygame.draw.circle(tela, (100, 25, 35), (365, 85), 5)
    pygame.draw.circle(tela, (180, 40, 45), (365, 85), 2)


def _preparar_cenarios():
    global tela, _campus_normal, _campus_invadido

    if _campus_normal is not None and _campus_invadido is not None:
        return

    tela_original = tela

    base = pygame.Surface((800, 420)).convert()
    tela = base
    _desenhar_campus_base()
    _cen_luz(280, 318, 85, (100, 165, 220), 22)
    _cen_luz(510, 318, 85, (100, 165, 220), 22)
    _cen_luz(400, 210, 150, (60, 115, 170), 18)
    _campus_normal = base.copy()

    invadido = pygame.Surface((800, 420)).convert()
    tela = invadido
    _desenhar_campus_base()

    sombra = pygame.Surface((800, 420), pygame.SRCALPHA)
    sombra.fill((3, 7, 16, 115))
    tela.blit(sombra, (0, 0))

    _desenhar_detalhes_invasao()
    _campus_invadido = invadido.copy()

    tela = tela_original


def desenhar_campus_normal():
    _preparar_cenarios()
    tela.blit(_campus_normal, (0, 0))


def desenhar_campus_invadido():
    _preparar_cenarios()
    tela.blit(_campus_invadido, (0, 0))


def desenhar_tela_inicial():
    desenhar_campus_normal()

    camada = pygame.Surface((800, 420), pygame.SRCALPHA)
    camada.fill((3, 8, 18, 100))
    tela.blit(camada, (0, 0))

    painel = pygame.Surface((570, 120), pygame.SRCALPHA)
    pygame.draw.rect(
        painel, (3, 9, 20, 225),
        (0, 0, 570, 120), border_radius=8
    )
    pygame.draw.rect(
        painel, (35, 130, 190, 230),
        (0, 0, 570, 120), 2, border_radius=8
    )
    tela.blit(painel, (115, 285))

    titulo = fonte.render("ESCAPE DA UFMA", True, BRANCO)
    tela.blit(titulo, titulo.get_rect(center=(400, 315)))

    mensagem = fonte_pequena.render(
        "A UNIVERSIDADE AINDA ESTA SEGURA...",
        True, (165, 205, 225)
    )
    tela.blit(mensagem, mensagem.get_rect(center=(400, 355)))

    instrucoes = fonte_pequena.render(
        "PRESSIONE A PARA INICIAR",
        True, AMARELO
    )
    tela.blit(instrucoes, instrucoes.get_rect(center=(400, 390)))

    pygame.draw.ellipse(tela, (10, 35, 65), botao_a)
    pygame.draw.ellipse(tela, AZUL, botao_a, 3)

    texto_a = fonte_botao.render("A", True, BRANCO)
    tela.blit(texto_a, texto_a.get_rect(center=botao_a.center))


def _desenhar_raio(pontos):
    pygame.draw.lines(tela, (35, 115, 220), False, pontos, 9)
    pygame.draw.lines(tela, (95, 190, 255), False, pontos, 4)
    pygame.draw.lines(tela, (220, 245, 255), False, pontos, 1)


def desenhar_invasao():
    global _flash_azul, _flash_branco

    tempo = pygame.time.get_ticks() - inicio_invasao

    desenhar_campus_invadido()

    if tempo >= 3500:
        return

    if _flash_azul is None:
        _flash_azul = pygame.Surface((800, 420), pygame.SRCALPHA)
        _flash_azul.fill((35, 105, 255, 42))

    if _flash_branco is None:
        _flash_branco = pygame.Surface((800, 420), pygame.SRCALPHA)
        _flash_branco.fill((210, 235, 255, 30))

    if (tempo // 320) % 2 == 0:
        tela.blit(_flash_azul, (0, 0))

    if tempo % 1100 < 85:
        tela.blit(_flash_branco, (0, 0))

    ciclo = (tempo // 260) % 3

    if ciclo == 0:
        _desenhar_raio([
            (105, 0), (125, 55), (105, 92),
            (145, 140), (130, 190)
        ])
        _desenhar_raio([
            (650, 0), (625, 48), (650, 88),
            (620, 135), (635, 185)
        ])
    elif ciclo == 1:
        _desenhar_raio([
            (390, 0), (365, 45), (390, 85),
            (355, 125), (375, 180)
        ])
        _desenhar_raio([
            (250, 0), (270, 40), (250, 75),
            (285, 115)
        ])

    titulo = fonte.render(
        "ALERTA! INVASAO ALIENIGENA!",
        True, (255, 75, 85)
    )
    tela.blit(titulo, titulo.get_rect(center=(400, 440)))

    mensagem = fonte_pequena.render(
        "A UFMA FOI INVADIDA. ENCONTRE UMA SAIDA!",
        True, BRANCO
    )
    tela.blit(mensagem, mensagem.get_rect(center=(400, 475)))