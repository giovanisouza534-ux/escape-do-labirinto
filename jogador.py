import os
import pygame

NOMES_DIRECOES = {
    "frente": "Down",
    "costas": "Up",
    "esquerda": "Left",
    "direita": "Right",
    "frente_esquerda": "DownLeft",
    "frente_direita": "DownRight",
    "costas_esquerda": "UpLeft",
    "costas_direita": "UpRight"
}

DIRECOES = {nome: [] for nome in NOMES_DIRECOES}
SPRITES_IDLE = {nome: [] for nome in NOMES_DIRECOES}

direcao_atual = "frente"
quadro_atual = 0
ultimo_tempo_animacao = 0
tempo_por_quadro = 110
ultima_posicao = None
esta_movendo = False
sprites_carregados = False
animacao_atual = "idle"

QUADROS_WALK = [
    (0, 0), (1, 0), (2, 0), (3, 0),
    (0, 1), (1, 1), (2, 1), (3, 1),
    (0, 2)
]

QUADROS_IDLE = [
    (0, 0), (1, 0), (2, 0), (3, 0),
    (0, 1), (1, 1), (2, 1), (3, 1),
    (0, 2), (1, 2), (2, 2), (3, 2),
    (0, 3), (1, 3)
]

TAMANHO_QUADRO = 256
TAMANHO_SPRITE = 50


def carregar_sprites():
    global sprites_carregados
    global DIRECOES, SPRITES_IDLE

    if sprites_carregados:
        return

    pasta = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "assets",
        "personagem"
    )

    imagens_walk = {}
    imagens_idle = {}

    for direcao, nome_arquivo in NOMES_DIRECOES.items():

        caminho_walk = os.path.join(
            pasta,
            f"GirlSample_Walk_{nome_arquivo}.png"
        )

        caminho_idle = os.path.join(
            pasta,
            f"GirlSample_ReadyIdle_{nome_arquivo}.png"
        )

        folha_walk = pygame.image.load(
            caminho_walk
        ).convert_alpha()

        folha_idle = pygame.image.load(
            caminho_idle
        ).convert_alpha()

        imagens_walk[direcao] = []

        for coluna, linha in QUADROS_WALK:

            retangulo = pygame.Rect(
                coluna * TAMANHO_QUADRO,
                linha * TAMANHO_QUADRO,
                TAMANHO_QUADRO,
                TAMANHO_QUADRO
            )

            quadro = folha_walk.subsurface(retangulo).copy()
            imagens_walk[direcao].append(quadro)

        imagens_idle[direcao] = []

        for coluna, linha in QUADROS_IDLE:

            retangulo = pygame.Rect(
                coluna * TAMANHO_QUADRO,
                linha * TAMANHO_QUADRO,
                TAMANHO_QUADRO,
                TAMANHO_QUADRO
            )

            quadro = folha_idle.subsurface(retangulo).copy()
            imagens_idle[direcao].append(quadro)

    todos_os_quadros = []

    for direcao in NOMES_DIRECOES:
        todos_os_quadros.extend(imagens_walk[direcao])
        todos_os_quadros.extend(imagens_idle[direcao])

    area_comum = None

    for quadro in todos_os_quadros:

        limites = quadro.get_bounding_rect()

        if limites.width > 0 and limites.height > 0:

            if area_comum is None:
                area_comum = limites.copy()
            else:
                area_comum.union_ip(limites)

    if area_comum is None:
        raise pygame.error("Nenhum sprite encontrado.")

    def preparar_quadro(imagem_original):

        quadro = imagem_original.subsurface(
            area_comum
        ).copy()

        largura, altura = quadro.get_size()

        escala = min(
            48 / largura,
            48 / altura
        )

        nova_largura = max(1, int(largura * escala))
        nova_altura = max(1, int(altura * escala))

        quadro = pygame.transform.scale(
            quadro,
            (nova_largura, nova_altura)
        )

        quadro_final = pygame.Surface(
            (TAMANHO_SPRITE, TAMANHO_SPRITE),
            pygame.SRCALPHA
        )

        pos_x = (TAMANHO_SPRITE - nova_largura) // 2
        pos_y = (TAMANHO_SPRITE - nova_altura) // 2

        quadro_final.blit(quadro, (pos_x, pos_y))

        return quadro_final

    novas_direcoes = {}
    novos_idles = {}

    for direcao in NOMES_DIRECOES:

        novas_direcoes[direcao] = [
            preparar_quadro(quadro)
            for quadro in imagens_walk[direcao]
        ]

        novos_idles[direcao] = [
            preparar_quadro(quadro)
            for quadro in imagens_idle[direcao]
        ]

    DIRECOES = novas_direcoes
    SPRITES_IDLE = novos_idles

    sprites_carregados = True


def desenhar_jogador(
    tela, jogador_x, jogador_y, tamanho_jogador,
    PRETO, VERDE, BRANCO
):

    global ultima_posicao
    global esta_movendo
    global quadro_atual
    global ultimo_tempo_animacao
    global direcao_atual
    global animacao_atual
    global tempo_por_quadro

    try:

        carregar_sprites()

        posicao_atual = (jogador_x, jogador_y)

        direcao_anterior = direcao_atual
        animacao_anterior = animacao_atual

        if ultima_posicao is not None:

            dx = jogador_x - ultima_posicao[0]
            dy = jogador_y - ultima_posicao[1]

            esta_movendo = dx != 0 or dy != 0

            if dx > 0 and dy > 0:
                direcao_atual = "frente_direita"

            elif dx < 0 and dy > 0:
                direcao_atual = "frente_esquerda"

            elif dx > 0 and dy < 0:
                direcao_atual = "costas_direita"

            elif dx < 0 and dy < 0:
                direcao_atual = "costas_esquerda"

            elif dx > 0:
                direcao_atual = "direita"

            elif dx < 0:
                direcao_atual = "esquerda"

            elif dy > 0:
                direcao_atual = "frente"

            elif dy < 0:
                direcao_atual = "costas"

        ultima_posicao = posicao_atual

        if esta_movendo:
            animacao_atual = "walk"
            tempo_por_quadro = 105
        else:
            animacao_atual = "idle"
            tempo_por_quadro = 150

        tempo_atual = pygame.time.get_ticks()

        if (
            direcao_atual != direcao_anterior
            or animacao_atual != animacao_anterior
        ):

            quadro_atual = 0
            ultimo_tempo_animacao = tempo_atual

        elif tempo_atual - ultimo_tempo_animacao >= tempo_por_quadro:

            if animacao_atual == "walk":
                total_quadros = 9
            else:
                total_quadros = 14

            quadro_atual = (quadro_atual + 1) % total_quadros
            ultimo_tempo_animacao = tempo_atual

        if animacao_atual == "walk":
            imagem = DIRECOES[direcao_atual][quadro_atual]
        else:
            imagem = SPRITES_IDLE[direcao_atual][quadro_atual]

        destino_x = jogador_x + tamanho_jogador // 2 - 25
        destino_y = jogador_y + tamanho_jogador // 2 - 25

        tela.blit(imagem, (destino_x, destino_y))

    except (FileNotFoundError, pygame.error, IndexError) as erro:

        print("Erro ao carregar sprites:", erro)

        pygame.draw.rect(
            tela, PRETO,
            (jogador_x + 3, jogador_y + 4, 30, 30)
        )

        pygame.draw.rect(
            tela, VERDE,
            (
                jogador_x,
                jogador_y,
                tamanho_jogador,
                tamanho_jogador
            )
        )

        pygame.draw.rect(
            tela, BRANCO,
            (jogador_x + 10, jogador_y + 7, 10, 5)
        )


def verificar_colisao(
    nova_x, nova_y, tamanho_jogador,
    fase_atual, obstaculos_por_fase
):

    jogador_teste = pygame.Rect(
        nova_x,
        nova_y,
        tamanho_jogador,
        tamanho_jogador
    )

    lista_obstaculos = obstaculos_por_fase[fase_atual]

    for obstaculo in lista_obstaculos:

        if jogador_teste.colliderect(obstaculo):
            return True

    return False


def movimentar_jogador(
    jogador_x, jogador_y, tamanho_jogador, velocidade,
    fase_atual, largura, obstaculos_por_fase,
    botao_cima, botao_esquerda, botao_baixo, botao_direita
):

    teclas = pygame.key.get_pressed()

    mouse_pressionado = pygame.mouse.get_pressed()[0]
    posicao_mouse = pygame.mouse.get_pos()

    movimento_x = 0
    movimento_y = 0

    velocidade = velocidade * 0.65

    if teclas[pygame.K_LEFT] or (
        mouse_pressionado and botao_esquerda.collidepoint(posicao_mouse)
    ):
        movimento_x -= velocidade

    if teclas[pygame.K_RIGHT] or (
        mouse_pressionado and botao_direita.collidepoint(posicao_mouse)
    ):
        movimento_x += velocidade

    if teclas[pygame.K_UP] or (
        mouse_pressionado and botao_cima.collidepoint(posicao_mouse)
    ):
        movimento_y -= velocidade

    if teclas[pygame.K_DOWN] or (
        mouse_pressionado and botao_baixo.collidepoint(posicao_mouse)
    ):
        movimento_y += velocidade

    if movimento_x != 0 and movimento_y != 0:
        movimento_x *= 0.7071
        movimento_y *= 0.7071

    nova_x = jogador_x + movimento_x

    nova_x = max(
        0,
        min(nova_x, largura - tamanho_jogador)
    )

    if not verificar_colisao(
        nova_x, jogador_y, tamanho_jogador,
        fase_atual, obstaculos_por_fase
    ):
        jogador_x = nova_x

    limite_y = 400 if fase_atual == 1 else 370

    nova_y = jogador_y + movimento_y

    nova_y = max(
        0,
        min(nova_y, limite_y - tamanho_jogador)
    )

    if not verificar_colisao(
        jogador_x, nova_y, tamanho_jogador,
        fase_atual, obstaculos_por_fase
    ):
        jogador_y = nova_y

    return jogador_x, jogador_y


def jogador_perto(
    jogador_x, jogador_y, tamanho_jogador, retangulo
):

    jogador_rect = pygame.Rect(
        jogador_x,
        jogador_y,
        tamanho_jogador,
        tamanho_jogador
    )

    area_interacao = retangulo.inflate(70, 70)

    return jogador_rect.colliderect(area_interacao)