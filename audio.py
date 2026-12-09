import pygame
import os
import random

BASE = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(BASE, "sons", "Audio")

ARQUIVOS = {
    "computador": ["computerNoise_000.ogg", "computerNoise_001.ogg", "computerNoise_002.ogg", "computerNoise_003.ogg"],
    "porta_abrindo": ["doorOpen_000.ogg", "doorOpen_001.ogg", "doorOpen_002.ogg"],
    "porta_fechando": ["doorClose_000.ogg", "doorClose_001.ogg", "doorClose_002.ogg"],
    "maquina": ["engineCircular_000.ogg", "engineCircular_001.ogg", "engineCircular_002.ogg", "engineCircular_003.ogg", "engineCircular_004.ogg"],
    "impacto": ["impactMetal_000.ogg", "impactMetal_001.ogg", "impactMetal_002.ogg", "impactMetal_003.ogg", "impactMetal_004.ogg"],
    "alien": ["slime_000.ogg", "slime_001.ogg"],
    "motor": ["spaceEngine_000.ogg", "spaceEngine_001.ogg", "spaceEngine_002.ogg", "spaceEngine_003.ogg"],
    "suspense": ["spaceEngineLow_000.ogg"]
}

sons = {}

def inicializar():
    global sons
    sons = {}

    print("\n===== AUDIO =====")
    print("Pasta:", PASTA)

    if not os.path.isdir(PASTA):
        print("ERRO: pasta nao encontrada!")
        return

    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init(44100, -16, 2, 1024)

        pygame.mixer.set_num_channels(16)
        print("MIXER ATIVO:", pygame.mixer.get_init())

    except Exception as erro:
        print("ERRO NO MIXER:", repr(erro))
        return

    total = 0

    for categoria, arquivos in ARQUIVOS.items():
        sons[categoria] = []

        for arquivo in arquivos:
            caminho = os.path.join(PASTA, arquivo)

            if os.path.isfile(caminho):
                try:
                    som = pygame.mixer.Sound(caminho)
                    sons[categoria].append(som)
                    total += 1
                    print("CARREGADO:", arquivo)
                except Exception as erro:
                    print("ERRO:", arquivo, repr(erro))
            else:
                print("NAO ENCONTRADO:", arquivo)

    print("TOTAL CARREGADO:", total)
    print("=================\n")

def tocar(nome, volume=0.5):
    lista = sons.get(nome, [])

    if lista:
        som = random.choice(lista)
        som.set_volume(volume)
        som.play()
    else:
        print("SOM INDISPONIVEL:", nome)

def parar_todos():
    if pygame.mixer.get_init():
        pygame.mixer.stop()

def tocar_musica(nome, volume=0.3, repetir=-1):
    arquivos = ARQUIVOS.get(nome, [])

    if arquivos and pygame.mixer.get_init():
        caminho = os.path.join(PASTA, arquivos[0])

        if os.path.isfile(caminho):
            try:
                pygame.mixer.music.load(caminho)
                pygame.mixer.music.set_volume(volume)
                pygame.mixer.music.play(repetir)
            except Exception as erro:
                print("ERRO MUSICA:", repr(erro))

def parar_musica():
    if pygame.mixer.get_init():
        pygame.mixer.music.stop()