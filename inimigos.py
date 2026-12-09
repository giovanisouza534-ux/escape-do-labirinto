import os
import pygame
import math

guardas = []
alienigenas = []
inimigos_masmorra = []

ultima_captura = 0
fase_atual = 1

sprites_aliens = {}
quadro_animacao = 0
tempo_animacao = 0

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PASTA_ALIENS = os.path.join(BASE_DIR, "assets", "aliens")

COLUNAS = 6
LINHAS = 8
TAMANHO_ALIEN = 72

DIRECOES = {
    "frente": 0,
    "baixo_esquerda": 1,
    "esquerda": 2,
    "cima_esquerda": 3,
    "costas": 4,
    "cima_direita": 5,
    "direita": 6,
    "baixo_direita": 7
}


def configurar(dados):
    globals().update(dados)


def carregar_sprite(nome):
    caminho = os.path.join(PASTA_ALIENS, nome + ".png")

    if not os.path.isfile(caminho):
        print("SPRITE NÃO ENCONTRADO:", caminho)
        return False

    try:
        imagem = pygame.image.load(caminho)

        try:
            imagem = imagem.convert_alpha()
        except pygame.error:
            pass

        if imagem.get_width() % COLUNAS != 0:
            print("Largura inválida:", caminho)
            return False

        if imagem.get_height() % LINHAS != 0:
            print("Altura inválida:", caminho)
            return False

        largura = imagem.get_width() // COLUNAS
        altura = imagem.get_height() // LINHAS

        direcoes = []

        for linha in range(LINHAS):
            quadros = []

            for coluna in range(COLUNAS):
                quadro = imagem.subsurface((
                    coluna * largura,
                    linha * altura,
                    largura,
                    altura
                )).copy()

                quadro = pygame.transform.scale(
                    quadro,
                    (TAMANHO_ALIEN, TAMANHO_ALIEN)
                )

                quadros.append(quadro)

            direcoes.append(quadros)

        sprites_aliens[nome] = direcoes

        print("SPRITE CARREGADO:", nome + ".png")
        return True

    except (pygame.error, OSError) as erro:
        print("ERRO AO CARREGAR:", caminho, erro)
        return False


def carregar_sprites():
    sprites_aliens.clear()

    carregar_sprite("walk")
    carregar_sprite("walk (1)")
    carregar_sprite("walk (2)")


def criar_inimigo(
    x, y, inicio, fim, velocidade,
    sprite=None, fallback="alien", rota=None
):
    return {
        "x": float(x),
        "y": float(y),
        "inicio": inicio,
        "fim": fim,
        "velocidade": velocidade,
        "direcao": 1,
        "sprite": sprite,
        "fallback": fallback,
        "centro": TAMANHO_ALIEN // 2 if sprite else 15,
        "rota": rota,
        "ponto_rota": 1,
        "olhando": (1, 0),
        "linha": DIRECOES["direita"]
    }


def inicializar():
    global guardas, alienigenas, inimigos_masmorra
    global ultima_captura, quadro_animacao, tempo_animacao

    carregar_sprites()

    # FASE 2
    guardas = [
        criar_inimigo(
            220, 220, 150, 690, 2.2,
            "walk", "guarda"
        )
    ]

    # FASE 4 - PATRULHA RETANGULAR
    rota_fase4 = [
        (350, 220),
        (450, 220),
        (450, 255),
        (350, 255)
    ]

    alienigenas = [
        criar_inimigo(
            350, 220, 350, 450, 1.7,
            "walk (1)", "alien",
            rota_fase4
        )
    ]

    # FASE 5
    inimigos_masmorra = [
        criar_inimigo(
            160, 145, 80, 700, 1.6,
            "walk", "alien"
        ),

        criar_inimigo(
            680, 245, 80, 700, 1.8,
            "walk (2)", "alien"
        )
    ]

    inimigos_masmorra[1]["direcao"] = -1
    inimigos_masmorra[1]["olhando"] = (-1, 0)
    inimigos_masmorra[1]["linha"] = DIRECOES["esquerda"]

    ultima_captura = 0
    quadro_animacao = 0
    tempo_animacao = pygame.time.get_ticks()


def atualizar_direcao(inimigo, dx, dy):
    if dx == 0 and dy == 0:
        return

    inimigo["olhando"] = (dx, dy)

    if abs(dx) > abs(dy) * 2:
        if dx > 0:
            inimigo["linha"] = DIRECOES["direita"]
        else:
            inimigo["linha"] = DIRECOES["esquerda"]

    elif abs(dy) > abs(dx) * 2:
        if dy > 0:
            inimigo["linha"] = DIRECOES["frente"]
        else:
            inimigo["linha"] = DIRECOES["costas"]

    elif dx < 0 and dy > 0:
        inimigo["linha"] = DIRECOES["baixo_esquerda"]

    elif dx < 0 and dy < 0:
        inimigo["linha"] = DIRECOES["cima_esquerda"]

    elif dx > 0 and dy < 0:
        inimigo["linha"] = DIRECOES["cima_direita"]

    elif dx > 0 and dy > 0:
        inimigo["linha"] = DIRECOES["baixo_direita"]


def mover_rota(inimigo):
    rota = inimigo["rota"]

    if not rota:
        return

    destino = rota[inimigo["ponto_rota"]]

    dx = destino[0] - inimigo["x"]
    dy = destino[1] - inimigo["y"]

    distancia = math.hypot(dx, dy)

    if distancia <= inimigo["velocidade"]:
        inimigo["x"] = float(destino[0])
        inimigo["y"] = float(destino[1])

        inimigo["ponto_rota"] = (
            inimigo["ponto_rota"] + 1
        ) % len(rota)

        proximo = rota[inimigo["ponto_rota"]]

        atualizar_direcao(
            inimigo,
            proximo[0] - inimigo["x"],
            proximo[1] - inimigo["y"]
        )

    else:
        movimento_x = dx / distancia
        movimento_y = dy / distancia

        inimigo["x"] += movimento_x * inimigo["velocidade"]
        inimigo["y"] += movimento_y * inimigo["velocidade"]

        atualizar_direcao(inimigo, dx, dy)


def mover_horizontal(inimigo):
    inimigo["x"] += (
        inimigo["velocidade"] * inimigo["direcao"]
    )

    if inimigo["x"] >= inimigo["fim"]:
        inimigo["x"] = inimigo["fim"]
        inimigo["direcao"] = -1
        atualizar_direcao(inimigo, -1, 0)

    elif inimigo["x"] <= inimigo["inicio"]:
        inimigo["x"] = inimigo["inicio"]
        inimigo["direcao"] = 1
        atualizar_direcao(inimigo, 1, 0)


def verificar_deteccao(inimigo):
    global ultima_captura

    px = globals().get("jogador_x", 60) + 15
    py = globals().get("jogador_y", 220) + 15

    centro = inimigo.get("centro", 15)

    gx = inimigo["x"] + centro
    gy = inimigo["y"] + centro

    distancia = math.hypot(px - gx, py - gy)

    olhando_x, olhando_y = inimigo.get(
        "olhando", (1, 0)
    )

    angulo_jogador = math.atan2(
        py - gy,
        px - gx
    )

    angulo_inimigo = math.atan2(
        olhando_y,
        olhando_x
    )

    diferenca = abs(
        (angulo_jogador - angulo_inimigo + math.pi)
        % (2 * math.pi) - math.pi
    )

    if distancia < 210 and diferenca < 0.48:
        agora = pygame.time.get_ticks()

        if agora - ultima_captura > 1800:
            ultima_captura = agora
            return True

    return False


def atualizar():
    global quadro_animacao, tempo_animacao

    if fase_atual == 2:
        lista = guardas

    elif fase_atual == 4:
        lista = alienigenas

    elif fase_atual == 5:
        lista = inimigos_masmorra

    else:
        return False

    agora = pygame.time.get_ticks()

    if agora - tempo_animacao >= 120:
        tempo_animacao = agora
        quadro_animacao = (quadro_animacao + 1) % COLUNAS

    for inimigo in lista:

        if inimigo.get("rota"):
            mover_rota(inimigo)
        else:
            mover_horizontal(inimigo)

        if verificar_deteccao(inimigo):
            return True

    return False


def desenhar_sprite(tela, inimigo):
    nome = inimigo.get("sprite")

    if nome not in sprites_aliens:
        desenhar_inimigo(
            tela,
            inimigo,
            inimigo.get("fallback", "alien")
        )
        return

    linha = inimigo.get(
        "linha",
        DIRECOES["direita"]
    )

    imagem = sprites_aliens[nome][linha][quadro_animacao]

    tela.blit(
        imagem,
        (int(inimigo["x"]), int(inimigo["y"]))
    )


def desenhar_inimigo(tela, inimigo, tipo):
    x = int(inimigo["x"])
    y = int(inimigo["y"])

    if tipo == "guarda":
        pygame.draw.rect(
            tela, (30, 90, 45),
            (x + 5, y + 12, 22, 20)
        )

        pygame.draw.rect(
            tela, (50, 180, 80),
            (x + 7, y + 2, 18, 15)
        )

        pygame.draw.rect(
            tela, (255, 255, 255),
            (x + 10, y + 7, 4, 4)
        )

        pygame.draw.rect(
            tela, (255, 255, 255),
            (x + 19, y + 7, 4, 4)
        )

        pygame.draw.rect(
            tela, (0, 0, 0),
            (x + 11, y + 8, 2, 2)
        )

        pygame.draw.rect(
            tela, (0, 0, 0),
            (x + 20, y + 8, 2, 2)
        )

    elif tipo == "alien":
        pygame.draw.ellipse(
            tela, (35, 190, 155),
            (x + 3, y + 2, 26, 25)
        )

        pygame.draw.ellipse(
            tela, (5, 35, 45),
            (x + 7, y + 9, 7, 9)
        )

        pygame.draw.ellipse(
            tela, (5, 35, 45),
            (x + 19, y + 9, 7, 9)
        )

        pygame.draw.rect(
            tela, (20, 110, 100),
            (x + 8, y + 25, 16, 12)
        )

        pygame.draw.rect(
            tela, (90, 255, 210),
            (x + 10, y + 12, 3, 3)
        )

        pygame.draw.rect(
            tela, (90, 255, 210),
            (x + 21, y + 12, 3, 3)
        )


def desenhar(tela, fase):
    if fase == 2:
        for guarda in guardas:
            desenhar_sprite(tela, guarda)

    elif fase == 4:
        for alien in alienigenas:
            desenhar_sprite(tela, alien)

    elif fase == 5:
        for inimigo in inimigos_masmorra:
            desenhar_sprite(tela, inimigo)