import os
import pygame
import jogador

PASTA = os.path.join("assets", "npc_mulher")
PASTA_FONTE = os.path.join("assets", "fonts")
ARQUIVO_FONTE = os.path.join(PASTA_FONTE, "PressStart2P-Regular.ttf")

PREFIXO = "Styl0o_Redo_iddle_001_dir"
PREFIXO_MATHEUS = "Businessman_Idle_dir"

PASTA_MATHEUS = os.path.join("assets", "npc_homem")
PASTA_MATHEUS_ALTERNATIVA = os.path.join("assets", "Npc homem")

TAMANHO_QUADRO = 256
TAMANHO_NPC = 50
ALTURA_PERSONAGEM = 42
LARGURA_PERSONAGEM = 34

sprites = {}
sprites_matheus = {}

retrato_amanda = None
retrato_sophia = None
retrato_matheus = None

fontes = {}
carregado = False

x = 430
y = 300

matheus_x = 400
matheus_y = 250

direcao_atual = 1
quadro_atual = 0
ultimo_quadro = 0

matheus_direcao = 1
matheus_quadro = 0
matheus_ultimo_quadro = 0

dialogo_ativo = False
dialogo_indice = 0
dialogo_personagem = None

falas = [
    ("AMANDA", "Você também viu o que aconteceu?"),
    ("SOPHIA", "O que está acontecendo aqui?"),
    ("AMANDA", "Os alienígenas surgiram depois de uma atividade estranha no laboratório."),
    ("AMANDA", "Alguns alunos foram levados. Outros correram para diferentes setores do campus."),
    ("SOPHIA", "Então preciso encontrar uma saída e descobrir o que está por trás disso."),
    ("AMANDA", "Procure informações na biblioteca. Talvez encontre algo que explique a invasão."),
    ("SOPHIA", "Vou até lá. Obrigada, Amanda.")
]

falas_matheus = [
    ("MATHEUS", "EI! Você é humana, né? Por favor, diz que sim."),
    ("SOPHIA", "Até onde eu sei. Por quê?"),
    ("MATHEUS", "Ótimo! Já estava ficando difícil encontrar alguém normal por aqui."),
    ("SOPHIA", "Você está fazendo piada numa situação dessas?"),
    ("MATHEUS", "Se eu parar de fazer piada, começo a entrar em pânico. Prefiro a piada."),
    ("SOPHIA", "Justo... Você sabe o que aconteceu na universidade?"),
    ("MATHEUS", "Tenho uma teoria. E ela envolve um laboratório, um experimento secreto e uma péssima ideia."),
    ("SOPHIA", "Isso parece específico demais para ser apenas uma teoria."),
    ("MATHEUS", "Porque eu encontrei uns arquivos estranhos no computador da biblioteca."),
    ("SOPHIA", "O que tinha neles?"),
    ("MATHEUS", "Uma pesquisa chamada PROJETO ORION. E adivinha? O arquivo foi apagado minutos antes da invasão."),
    ("SOPHIA", "Você está dizendo que alguém sabia que isso ia acontecer?"),
    ("MATHEUS", "Ou pior... alguém pode ter provocado tudo isso."),
    ("SOPHIA", "Precisamos descobrir o que é esse Projeto Orion."),
    ("MATHEUS", "Concordo. Mas primeiro, pegue aquele pendrive perto do computador."),
    ("SOPHIA", "E você vai fazer o quê?"),
    ("MATHEUS", "Vou ficar aqui protegendo a biblioteca."),
    ("SOPHIA", "Você está escondido atrás de uma estante."),
    ("MATHEUS", "É uma posição estratégica! Boa sorte, Sophia."),
    ("SOPHIA", "Você é impossível... Até mais, Matheus.")
]


def preparar_retrato(imagem, largura=96, altura=96):
    limite = imagem.get_bounding_rect()

    if limite.width <= 0 or limite.height <= 0:
        return pygame.Surface((largura, altura), pygame.SRCALPHA)

    imagem = imagem.subsurface(limite).copy()

    proporcao = min(
        largura / imagem.get_width(),
        altura / imagem.get_height()
    )

    novo_tamanho = (
        max(1, int(imagem.get_width() * proporcao)),
        max(1, int(imagem.get_height() * proporcao))
    )

    imagem = pygame.transform.scale(imagem, novo_tamanho)

    superficie = pygame.Surface(
        (largura, altura),
        pygame.SRCALPHA
    )

    posicao = imagem.get_rect(center=(largura // 2, altura // 2))
    superficie.blit(imagem, posicao)

    return superficie


def carregar_fontes():
    global fontes

    if fontes:
        return

    try:
        fontes = {
            "nome": pygame.font.Font(ARQUIVO_FONTE, 11),
            "fala": pygame.font.Font(ARQUIVO_FONTE, 8),
            "instrucao": pygame.font.Font(ARQUIVO_FONTE, 7),
            "interacao": pygame.font.Font(ARQUIVO_FONTE, 7)
        }
    except (pygame.error, OSError):
        fontes = {
            "nome": pygame.font.SysFont("Arial", 11, bold=True),
            "fala": pygame.font.SysFont("Arial", 12),
            "instrucao": pygame.font.SysFont("Arial", 10, bold=True),
            "interacao": pygame.font.SysFont("Arial", 10, bold=True)
        }


def carregar_retrato_sophia():
    global retrato_sophia

    jogador.carregar_sprites()

    quadros = jogador.SPRITES_IDLE.get("frente", [])

    if quadros:
        retrato_sophia = preparar_retrato(quadros[0])


def preparar_imagem(imagem, largura, altura):
    proporcao = min(
        largura / imagem.get_width(),
        altura / imagem.get_height()
    )

    novo_tamanho = (
        max(1, int(imagem.get_width() * proporcao)),
        max(1, int(imagem.get_height() * proporcao))
    )

    return pygame.transform.scale(imagem, novo_tamanho)


def preparar_quadro_npc(imagem):
    quadro_redimensionado = preparar_imagem(
        imagem,
        LARGURA_PERSONAGEM,
        ALTURA_PERSONAGEM
    )

    superficie = pygame.Surface(
        (TAMANHO_NPC, TAMANHO_NPC),
        pygame.SRCALPHA
    )

    posicao = quadro_redimensionado.get_rect(
        midbottom=(TAMANHO_NPC // 2, TAMANHO_NPC - 2)
    )

    superficie.blit(quadro_redimensionado, posicao)

    return superficie


def carregar_personagem(pasta, prefixo):
    sprites_personagem = {}
    retrato = None

    for direcao in range(1, 9):
        caminho = os.path.join(
            pasta,
            prefixo + str(direcao) + ".png"
        )

        try:
            imagem = pygame.image.load(caminho).convert_alpha()
            frames = []

            for linha in range(5):
                for coluna in range(5):
                    area = pygame.Rect(
                        coluna * TAMANHO_QUADRO,
                        linha * TAMANHO_QUADRO,
                        TAMANHO_QUADRO,
                        TAMANHO_QUADRO
                    )

                    quadro = imagem.subsurface(area).copy()
                    limite = quadro.get_bounding_rect()

                    if limite.width <= 0 or limite.height <= 0:
                        continue

                    quadro = quadro.subsurface(limite).copy()

                    if direcao == 1 and linha == 0 and coluna == 0:
                        retrato = preparar_retrato(quadro)

                    frames.append(preparar_quadro_npc(quadro))

            sprites_personagem[direcao] = frames

        except (pygame.error, OSError, ValueError):
            sprites_personagem[direcao] = []

    return sprites_personagem, retrato


def carregar_sprites():
    global sprites, sprites_matheus
    global retrato_amanda, retrato_matheus
    global carregado

    if carregado:
        return

    sprites, retrato_amanda = carregar_personagem(
        PASTA,
        PREFIXO
    )

    pasta_matheus = PASTA_MATHEUS

    if not os.path.isdir(pasta_matheus):
        pasta_matheus = PASTA_MATHEUS_ALTERNATIVA

    sprites_matheus, retrato_matheus = carregar_personagem(
        pasta_matheus,
        PREFIXO_MATHEUS
    )

    carregar_retrato_sophia()
    carregar_fontes()

    carregado = True


def inicializar():
    global quadro_atual, ultimo_quadro
    global dialogo_ativo, dialogo_indice
    global direcao_atual
    global matheus_quadro, matheus_ultimo_quadro
    global matheus_direcao, dialogo_personagem

    carregar_sprites()

    quadro_atual = 0
    ultimo_quadro = pygame.time.get_ticks()
    direcao_atual = 1

    matheus_quadro = 0
    matheus_ultimo_quadro = pygame.time.get_ticks()
    matheus_direcao = 1

    dialogo_ativo = False
    dialogo_indice = 0
    dialogo_personagem = None


def jogador_perto(jogador_x, jogador_y, tamanho):
    centro_x = jogador_x + tamanho // 2
    centro_y = jogador_y + tamanho // 2

    distancia = pygame.math.Vector2(
        centro_x - x,
        centro_y - y
    ).length()

    return distancia <= 85


def jogador_perto_matheus(jogador_x, jogador_y, tamanho):
    centro_x = jogador_x + tamanho // 2
    centro_y = jogador_y + tamanho // 2

    distancia = pygame.math.Vector2(
        centro_x - matheus_x,
        centro_y - matheus_y
    ).length()

    return distancia <= 85


def calcular_direcao(jogador_x, jogador_y, tamanho, personagem_x, personagem_y):
    centro_x = jogador_x + tamanho // 2
    centro_y = jogador_y + tamanho // 2

    dx = centro_x - personagem_x
    dy = centro_y - personagem_y

    if abs(dx) > abs(dy) * 1.5:
        return 3 if dx < 0 else 7

    elif abs(dy) > abs(dx) * 1.5:
        return 5 if dy < 0 else 1

    elif dx < 0 and dy < 0:
        return 4
    elif dx > 0 and dy < 0:
        return 6
    elif dx < 0 and dy > 0:
        return 2
    elif dx > 0 and dy > 0:
        return 8

    return 1


def atualizar_direcao(jogador_x, jogador_y, tamanho):
    global direcao_atual

    direcao_atual = calcular_direcao(
        jogador_x,
        jogador_y,
        tamanho,
        x,
        y
    )


def atualizar_direcao_matheus(jogador_x, jogador_y, tamanho):
    global matheus_direcao

    matheus_direcao = calcular_direcao(
        jogador_x,
        jogador_y,
        tamanho,
        matheus_x,
        matheus_y
    )


def atualizar(jogador_x, jogador_y, tamanho):
    global quadro_atual, ultimo_quadro

    atualizar_direcao(jogador_x, jogador_y, tamanho)

    if dialogo_ativo:
        return

    agora = pygame.time.get_ticks()

    if agora - ultimo_quadro >= 120:
        frames = sprites.get(direcao_atual, [])

        if frames:
            quadro_atual = (quadro_atual + 1) % len(frames)

        ultimo_quadro = agora


def atualizar_matheus(jogador_x, jogador_y, tamanho):
    global matheus_quadro, matheus_ultimo_quadro

    atualizar_direcao_matheus(jogador_x, jogador_y, tamanho)

    if dialogo_ativo:
        return

    agora = pygame.time.get_ticks()

    if agora - matheus_ultimo_quadro >= 120:
        frames = sprites_matheus.get(matheus_direcao, [])

        if frames:
            matheus_quadro = (matheus_quadro + 1) % len(frames)

        matheus_ultimo_quadro = agora


def iniciar_dialogo():
    global dialogo_ativo, dialogo_indice, dialogo_personagem

    if dialogo_ativo:
        return

    dialogo_ativo = True
    dialogo_indice = 0
    dialogo_personagem = "amanda"


def iniciar_dialogo_matheus():
    global dialogo_ativo, dialogo_indice, dialogo_personagem

    if dialogo_ativo:
        return

    dialogo_ativo = True
    dialogo_indice = 0
    dialogo_personagem = "matheus"


def avancar_dialogo():
    global dialogo_ativo, dialogo_indice, dialogo_personagem

    if not dialogo_ativo:
        return

    falas_atuais = falas_matheus if dialogo_personagem == "matheus" else falas

    dialogo_indice += 1

    if dialogo_indice >= len(falas_atuais):
        dialogo_ativo = False
        dialogo_indice = 0
        dialogo_personagem = None


def desenhar_personagem(tela, frames, quadro, personagem_x, personagem_y, cor):
    pygame.draw.ellipse(
        tela,
        (10, 15, 20),
        (personagem_x - 13, personagem_y + 19, 26, 6)
    )

    if frames:
        imagem = frames[quadro % len(frames)]
        retangulo = imagem.get_rect(
            center=(int(personagem_x), int(personagem_y))
        )
        tela.blit(imagem, retangulo)
    else:
        pygame.draw.rect(
            tela,
            cor,
            (personagem_x - 15, personagem_y - 20, 30, 40)
        )


def desenhar(tela, jogador_x, jogador_y, tamanho, fase):
    if fase == 1:
        atualizar_direcao(jogador_x, jogador_y, tamanho)

        desenhar_personagem(
            tela,
            sprites.get(direcao_atual, []),
            quadro_atual,
            x,
            y,
            (210, 100, 160)
        )

        if jogador_perto(jogador_x, jogador_y, tamanho) and not dialogo_ativo:
            texto = fontes["interacao"].render(
                "A - CONVERSAR",
                True,
                (255, 180, 220)
            )

            tela.blit(
                texto,
                texto.get_rect(center=(x, y - 35))
            )

    elif fase == 3:
        atualizar_direcao_matheus(jogador_x, jogador_y, tamanho)

        desenhar_personagem(
            tela,
            sprites_matheus.get(matheus_direcao, []),
            matheus_quadro,
            matheus_x,
            matheus_y,
            (60, 220, 110)
        )

        if jogador_perto_matheus(jogador_x, jogador_y, tamanho) and not dialogo_ativo:
            texto = fontes["interacao"].render(
                "A - CONVERSAR",
                True,
                (100, 255, 140)
            )

            tela.blit(
                texto,
                texto.get_rect(center=(matheus_x, matheus_y - 35))
            )


def desenhar_dialogo(tela):
    if not dialogo_ativo:
        return

    largura, altura = tela.get_size()

    falas_atuais = falas_matheus if dialogo_personagem == "matheus" else falas
    nome, fala = falas_atuais[dialogo_indice]

    if nome == "AMANDA":
        destaque = (255, 90, 180)
        fundo = (38, 10, 31)
        fundo_interno = (65, 18, 49)
        cor_fala = (255, 190, 225)
        retrato = retrato_amanda

    elif nome == "MATHEUS":
        destaque = (50, 255, 115)
        fundo = (7, 27, 18)
        fundo_interno = (12, 55, 31)
        cor_fala = (175, 255, 195)
        retrato = retrato_matheus

    else:
        destaque = (65, 185, 255)
        fundo = (7, 20, 42)
        fundo_interno = (12, 39, 70)
        cor_fala = (185, 225, 255)
        retrato = retrato_sophia

    painel = pygame.Rect(45, 285, largura - 90, 130)

    pygame.draw.rect(tela, fundo, painel)
    pygame.draw.rect(tela, destaque, painel, 3)
    pygame.draw.rect(
        tela,
        fundo_interno,
        painel.inflate(-10, -10),
        1
    )

    pygame.draw.line(
        tela,
        destaque,
        (170, 301),
        (170, 395),
        2
    )

    retrato_area = pygame.Rect(58, 296, 104, 104)

    pygame.draw.rect(tela, fundo_interno, retrato_area)
    pygame.draw.rect(tela, destaque, retrato_area, 2)

    if retrato:
        posicao = retrato.get_rect(center=retrato_area.center)
        tela.blit(retrato, posicao)
    else:
        pygame.draw.rect(
            tela,
            destaque,
            (91, 325, 35, 45)
        )

    texto_nome = fontes["nome"].render(nome, True, destaque)
    tela.blit(texto_nome, (182, 300))

    palavras = fala.split()
    linhas = []
    linha = ""

    largura_texto = painel.right - 200

    for palavra in palavras:
        teste = linha + palavra + " "

        if fontes["fala"].size(teste)[0] > largura_texto:
            if linha:
                linhas.append(linha.strip())
            linha = palavra + " "
        else:
            linha = teste

    if linha:
        linhas.append(linha.strip())

    for indice, texto in enumerate(linhas[:3]):
        renderizado = fontes["fala"].render(
            texto,
            True,
            cor_fala
        )

        tela.blit(
            renderizado,
            (182, 329 + indice * 18)
        )

    instrucao = fontes["instrucao"].render(
        "B - AVANCAR",
        True,
        destaque
    )

    tela.blit(
        instrucao,
        (
            painel.right - instrucao.get_width() - 15,
            painel.bottom - 22
        )
    )