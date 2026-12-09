import pygame


def criar_obstaculos():

    obstaculos_fase1 = [
        pygame.Rect(190, 55, 410, 195),
        pygame.Rect(88, 112, 40, 40),
        pygame.Rect(118, 312, 40, 40),
        pygame.Rect(678, 122, 40, 40),
        pygame.Rect(708, 312, 40, 40)
    ]

    obstaculos_fase2 = [
        pygame.Rect(0, 70, 800, 60),
        pygame.Rect(0, 340, 800, 60),
        pygame.Rect(0, 70, 40, 330),
        pygame.Rect(760, 70, 40, 150),
        pygame.Rect(760, 290, 40, 110)
    ]

    obstaculos_fase3 = [
        pygame.Rect(0, 70, 800, 60),
        pygame.Rect(0, 340, 800, 60),
        pygame.Rect(0, 70, 40, 330),
        pygame.Rect(760, 70, 40, 150),
        pygame.Rect(760, 290, 40, 110),
        pygame.Rect(147, 167, 61, 91),
        pygame.Rect(297, 167, 61, 91),
        pygame.Rect(447, 167, 61, 91),
        pygame.Rect(597, 167, 61, 91),
        pygame.Rect(80, 270, 65, 45),
        pygame.Rect(500, 285, 45, 38),
        pygame.Rect(225, 290, 25, 20),
        pygame.Rect(385, 285, 27, 22)
    ]

    obstaculos_fase4 = [
        pygame.Rect(0, 70, 800, 60),
        pygame.Rect(0, 340, 800, 60),
        pygame.Rect(0, 70, 40, 330),
        pygame.Rect(760, 70, 40, 150),
        pygame.Rect(760, 290, 40, 110),
        pygame.Rect(147, 167, 106, 51),
        pygame.Rect(347, 167, 106, 51),
        pygame.Rect(547, 167, 106, 51),
        pygame.Rect(220, 300, 120, 18),

        # Equipamento deslocado para liberar a patrulha
        pygame.Rect(560, 270, 55, 45)
    ]

    obstaculos_fase5 = [
        pygame.Rect(0, 70, 800, 60),
        pygame.Rect(0, 340, 800, 60),
        pygame.Rect(0, 70, 40, 330),
        pygame.Rect(760, 70, 40, 150),
        pygame.Rect(760, 290, 40, 110),
        pygame.Rect(267, 167, 51, 71),
        pygame.Rect(447, 257, 51, 71)
    ]

    return {
        1: obstaculos_fase1,
        2: obstaculos_fase2,
        3: obstaculos_fase3,
        4: obstaculos_fase4,
        5: obstaculos_fase5
    }