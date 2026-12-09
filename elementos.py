import pygame


def configurar(dados):
    for nome, valor in dados.items():
        if not nome.startswith("__"):
            globals()[nome] = valor


def desenhar_luz_emergencia(x, y):
    pygame.draw.ellipse(tela, (55, 12, 18), (x - 24, y - 14, 48, 29))
    pygame.draw.rect(tela, PRETO, (x - 19, y - 11, 38, 23))
    pygame.draw.rect(tela, (65, 68, 78), (x - 16, y - 9, 32, 19))
    pygame.draw.rect(tela, (100, 35, 42), (x - 13, y - 6, 26, 13))
    pygame.draw.rect(tela, VERMELHO, (x - 10, y - 4, 20, 9))
    pygame.draw.rect(tela, (255, 105, 95), (x - 5, y - 3, 10, 6))
    pygame.draw.line(tela, BRANCO, (x - 8, y - 5), (x - 3, y - 5), 1)
    pygame.draw.line(tela, (120, 35, 40), (x - 13, y + 9), (x + 13, y + 9), 2)
    pygame.draw.circle(tela, (255, 75, 65), (x, y + 14), 2)


def desenhar_placa(x, texto):
    pygame.draw.rect(tela, PRETO, (x + 4, 87, 57, 21))
    pygame.draw.rect(tela, (65, 72, 82), (x + 5, 88, 55, 19))
    pygame.draw.rect(tela, (90, 95, 105), (x + 6, 89, 53, 17))
    pygame.draw.rect(tela, (185, 190, 185), (x + 7, 90, 51, 14))
    pygame.draw.line(tela, BRANCO, (x + 9, 91), (x + 55, 91), 1)

    legenda = fonte_pequena.render(texto, True, PRETO)
    legenda_rect = legenda.get_rect(center=(x + 32, 97))
    tela.blit(legenda, legenda_rect)

    pygame.draw.circle(tela, (70, 75, 80), (x + 9, 105), 1)
    pygame.draw.circle(tela, (70, 75, 80), (x + 56, 105), 1)


def desenhar_detalhes_corredor():
    pygame.draw.rect(tela, (25, 28, 38), (25, 137, 750, 190))
    pygame.draw.rect(tela, (45, 49, 59), (28, 140, 744, 184), 2)

    for y in (155, 205, 255, 305):
        pygame.draw.line(tela, (48, 52, 63), (30, y), (770, y), 1)

    for x in (110, 270, 440, 610):
        pygame.draw.line(tela, (42, 46, 56), (x, 140), (x, 325), 2)
        pygame.draw.line(tela, (75, 78, 88), (x + 3, 140), (x + 3, 325), 1)

    pygame.draw.rect(tela, (35, 38, 48), (45, 145, 5, 160))
    pygame.draw.rect(tela, (95, 100, 110), (45, 145, 2, 160))
    pygame.draw.rect(tela, (35, 38, 48), (745, 145, 5, 160))
    pygame.draw.rect(tela, (95, 100, 110), (748, 145, 2, 160))

    pygame.draw.polygon(
        tela,
        (24, 27, 35),
        [(65, 165), (95, 157), (125, 178), (110, 190), (78, 181)]
    )
    pygame.draw.lines(
        tela,
        (100, 103, 110),
        False,
        [(95, 157), (90, 169), (103, 177), (98, 185)],
        2
    )
    pygame.draw.lines(
        tela,
        (75, 78, 85),
        False,
        [(103, 177), (116, 174), (125, 178)],
        1
    )

    pygame.draw.polygon(
        tela,
        (22, 27, 32),
        [(550, 150), (580, 146), (600, 162), (587, 180), (560, 174)]
    )
    pygame.draw.lines(
        tela,
        (95, 100, 105),
        False,
        [(580, 146), (575, 160), (587, 180)],
        2
    )

    pygame.draw.rect(tela, (55, 58, 68), (180, 205, 18, 13))
    pygame.draw.rect(tela, (30, 34, 42), (178, 203, 22, 4))
    pygame.draw.rect(tela, BRANCO, (183, 207, 12, 8))
    pygame.draw.line(tela, CINZA, (185, 210), (193, 210), 1)

    pygame.draw.rect(tela, (95, 80, 65), (185, 275, 20, 12))
    pygame.draw.rect(tela, (200, 195, 175), (188, 277, 14, 8))
    pygame.draw.line(tela, CINZA, (188, 279), (201, 279), 1)

    pygame.draw.rect(tela, (55, 58, 68), (520, 180, 15, 18))
    pygame.draw.rect(tela, BRANCO, (523, 183, 9, 12))
    pygame.draw.line(tela, (100, 105, 115), (520, 180), (535, 180), 2)

    pygame.draw.ellipse(tela, (12, 35, 24), (390, 287, 75, 34))
    pygame.draw.circle(tela, (35, 100, 45), (420, 300), 10)
    pygame.draw.circle(tela, VERDE_ALIEN, (420, 298), 8)
    pygame.draw.circle(tela, (155, 235, 100), (417, 295), 3)
    pygame.draw.circle(tela, VERDE_ALIEN, (435, 310), 5)
    pygame.draw.circle(tela, (90, 190, 75), (405, 310), 4)
    pygame.draw.line(tela, (75, 150, 55), (420, 305), (410, 318), 2)
    pygame.draw.line(tela, (75, 150, 55), (430, 305), (444, 317), 2)

    pygame.draw.line(tela, (150, 105, 45), (55, 155), (125, 180), 6)
    pygame.draw.line(tela, AMARELO, (55, 153), (125, 178), 3)
    pygame.draw.line(tela, PRETO, (65, 157), (75, 165), 3)
    pygame.draw.line(tela, PRETO, (90, 167), (100, 175), 3)

    pygame.draw.line(tela, PRETO, (320, 285), (330, 295), 2)
    pygame.draw.line(tela, PRETO, (330, 295), (325, 305), 2)

    pygame.draw.rect(tela, (75, 25, 35), (350, 145, 55, 8))
    pygame.draw.rect(tela, (130, 35, 40), (353, 147, 49, 4))

    for x in (355, 370, 385):
        pygame.draw.rect(tela, AMARELO, (x, 147, 8, 4))

    pygame.draw.line(tela, (15, 18, 24), (235, 145), (250, 160), 3)
    pygame.draw.line(tela, (15, 18, 24), (250, 160), (244, 177), 3)
    pygame.draw.line(tela, (95, 98, 105), (235, 145), (250, 160), 1)

    pygame.draw.rect(tela, (18, 22, 28), (650, 280, 50, 18))
    pygame.draw.rect(tela, (55, 58, 65), (653, 277, 42, 5))
    pygame.draw.line(tela, (100, 105, 110), (655, 284), (690, 284), 1)

    pygame.draw.polygon(
        tela,
        (20, 24, 29),
        [(285, 315), (300, 300), (315, 315), (307, 322), (292, 321)]
    )
    pygame.draw.line(tela, (90, 90, 95), (300, 300), (307, 322), 1)

    pygame.draw.circle(tela, (12, 35, 20), (700, 230), 17)
    pygame.draw.circle(tela, (35, 100, 45), (700, 230), 10)
    pygame.draw.circle(tela, VERDE_ALIEN, (700, 230), 6)
    pygame.draw.circle(tela, (155, 235, 100), (698, 228), 2)


def desenhar_portas_salas():
    salas = [
        (120, "SALA 01"),
        (300, "SALA 02"),
        (480, "SALA 03"),
        (640, "SALA 04")
    ]

    for x, nome in salas:
        pygame.draw.rect(tela, PRETO, (x - 4, 101, 73, 33))
        pygame.draw.rect(tela, (45, 48, 58), (x - 1, 103, 67, 29))
        pygame.draw.rect(tela, (65, 42, 30), (x + 1, 106, 63, 23))
        pygame.draw.rect(tela, MARROM, (x + 3, 108, 59, 19))

        pygame.draw.rect(tela, (35, 55, 70), (x + 9, 111, 27, 13))
        pygame.draw.rect(tela, JANELA, (x + 12, 113, 21, 9))
        pygame.draw.line(tela, (175, 220, 225), (x + 13, 114), (x + 29, 114), 1)

        pygame.draw.rect(tela, (35, 45, 55), (x + 40, 110, 17, 15))
        pygame.draw.line(tela, (90, 100, 110), (x + 42, 112), (x + 55, 112), 1)

        pygame.draw.circle(tela, AMARELO, (x + 53, 119), 3)
        pygame.draw.circle(tela, (255, 235, 150), (x + 52, 118), 1)

        pygame.draw.line(tela, (150, 110, 70), (x + 5, 126), (x + 59, 126), 1)
        pygame.draw.line(tela, (35, 30, 25), (x + 7, 130), (x + 58, 130), 1)

        desenhar_placa(x, nome)


def desenhar_estante(x, y):
    pygame.draw.rect(tela, PRETO, (x - 3, y - 3, 61, 91))
    pygame.draw.rect(tela, (45, 29, 22), (x - 1, y - 1, 57, 87))
    pygame.draw.rect(tela, (65, 40, 27), (x + 1, y + 1, 53, 83))
    pygame.draw.rect(tela, (105, 68, 42), (x + 3, y + 3, 49, 79))

    pygame.draw.rect(tela, (40, 27, 22), (x + 3, y + 39, 49, 6))
    pygame.draw.line(tela, (170, 125, 75), (x + 4, y + 4), (x + 51, y + 4), 2)

    cores_livros = [
        (190, 45, 45),
        (40, 90, 170),
        (220, 190, 70),
        (55, 140, 80),
        (130, 70, 160)
    ]

    for i, cor in enumerate(cores_livros):
        bx = x + 6 + i * 9

        pygame.draw.rect(tela, (30, 25, 25), (bx - 1, y + 8, 9, 30))
        pygame.draw.rect(tela, cor, (bx, y + 9, 7, 28))
        pygame.draw.line(tela, (230, 220, 190), (bx + 1, y + 11), (bx + 1, y + 33), 1)
        pygame.draw.line(tela, (25, 20, 20), (bx + 5, y + 10), (bx + 5, y + 35), 1)

        pygame.draw.rect(tela, (30, 25, 25), (bx - 1, y + 49, 9, 29))
        pygame.draw.rect(tela, cor, (bx, y + 50, 7, 27))
        pygame.draw.line(tela, (230, 220, 190), (bx + 1, y + 52), (bx + 1, y + 75), 1)

    pygame.draw.line(tela, (175, 130, 80), (x + 4, y + 42), (x + 51, y + 42), 2)
    pygame.draw.line(tela, (55, 35, 25), (x + 4, y + 82), (x + 52, y + 82), 2)


def desenhar_controles():
    pygame.draw.rect(tela, (3, 5, 10), (20, 430, 230, 125), border_radius=12)
    pygame.draw.rect(tela, (25, 35, 48), (23, 433, 224, 119), border_radius=10)
    pygame.draw.rect(tela, (55, 75, 95), (20, 430, 230, 125), 2, border_radius=12)
    pygame.draw.line(tela, (85, 140, 175), (35, 433), (235, 433), 1)
    pygame.draw.line(tela, (25, 45, 65), (35, 548), (235, 548), 1)

    pygame.draw.rect(tela, (3, 5, 10), (600, 430, 190, 125), border_radius=12)
    pygame.draw.rect(tela, (25, 35, 48), (603, 433, 184, 119), border_radius=10)
    pygame.draw.rect(tela, (55, 75, 95), (600, 430, 190, 125), 2, border_radius=12)
    pygame.draw.line(tela, (85, 140, 175), (615, 433), (775, 433), 1)
    pygame.draw.line(tela, (25, 45, 65), (615, 548), (775, 548), 1)

    for botao in [botao_cima, botao_esquerda, botao_baixo, botao_direita]:
        pygame.draw.rect(tela, PRETO, botao.inflate(7, 7), border_radius=8)
        pygame.draw.rect(tela, (30, 48, 65), botao, border_radius=8)
        pygame.draw.rect(tela, (65, 95, 120), botao.inflate(-4, -4), border_radius=6)
        pygame.draw.rect(tela, (115, 150, 175), botao, 2, border_radius=8)
        pygame.draw.line(
            tela,
            (155, 190, 210),
            (botao.left + 7, botao.top + 5),
            (botao.right - 7, botao.top + 5),
            1
        )

    pygame.draw.polygon(tela, BRANCO, [(122, 450), (108, 475), (136, 475)])
    pygame.draw.polygon(tela, BRANCO, [(45, 518), (80, 503), (80, 531)])
    pygame.draw.polygon(tela, BRANCO, [(122, 540), (108, 515), (136, 515)])
    pygame.draw.polygon(tela, BRANCO, [(200, 518), (165, 503), (165, 531)])

    pygame.draw.ellipse(tela, PRETO, botao_a.inflate(8, 8))
    pygame.draw.ellipse(tela, (15, 40, 85), botao_a)
    pygame.draw.ellipse(tela, (25, 75, 145), botao_a.inflate(-4, -4))
    pygame.draw.ellipse(tela, AZUL, botao_a.inflate(-8, -8))
    pygame.draw.ellipse(tela, (115, 185, 255), botao_a, 3)
    pygame.draw.arc(tela, (180, 215, 255), botao_a.inflate(-10, -10), 0.3, 2.4, 2)

    pygame.draw.ellipse(tela, PRETO, botao_b.inflate(8, 8))
    pygame.draw.ellipse(tela, (75, 35, 15), botao_b)
    pygame.draw.ellipse(tela, (145, 65, 20), botao_b.inflate(-4, -4))
    pygame.draw.ellipse(tela, LARANJA, botao_b.inflate(-8, -8))
    pygame.draw.ellipse(tela, (255, 195, 115), botao_b, 3)
    pygame.draw.arc(tela, (255, 220, 170), botao_b.inflate(-10, -10), 0.3, 2.4, 2)

    texto_a = fonte_botao.render("A", True, BRANCO)
    texto_b = fonte_botao.render("B", True, BRANCO)

    tela.blit(texto_a, texto_a.get_rect(center=botao_a.center))
    tela.blit(texto_b, texto_b.get_rect(center=botao_b.center))