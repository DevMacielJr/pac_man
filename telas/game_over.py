import pygame
from pgzero.actor import Actor
from pgzero.rect import Rect

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480

# =========================
# CARREGA IMAGEM DE FUNDO
# =========================
game_over_bg = pygame.image.load(
    "images/game_over.png"
).convert_alpha()

game_over_bg = pygame.transform.scale(
    game_over_bg, (SCREEN_WIDTH, SCREEN_HEIGHT)
)

# =========================
# CARREGA FONTE PERSONALIZADA
# =========================
font_game_over = pygame.font.Font(
    "outros/BBHHegarty-Regular.ttf", 72
)

font_small = pygame.font.Font(
    "outros/BBHHegarty-Regular.ttf", 28
)

font_button = pygame.font.Font(
    "outros/BBHHegarty-Regular.ttf", 36
)

# =========================
# BOTÃO VOLTAR AO MENU (DESENHADO SÓ PARA EFEITO VISUAL)
# =========================
botao_voltar_rect = Rect(
    SCREEN_WIDTH // 2 - 150,  # x
    300,                      # y
    300,                      # largura
    60                        # altura
)

# =========================
# DESENHO DA TELA
# =========================
def draw_game_over(screen):
    # Fundo
    screen.blit(game_over_bg, (0, 0))

    # Texto principal - GAME OVER em preto
    texto = font_game_over.render(
        "GAME OVER", True, (0, 0, 0)
    )
    screen.blit(
        texto,
        (
            SCREEN_WIDTH // 2 - texto.get_width() // 2,
            120
        )
    )

    # Texto menor informativo
    texto_info = font_small.render(
        "Pressione SPACE para voltar ao menu inicial", True, (0, 0, 0)
    )
    screen.blit(
        texto_info,
        (
            SCREEN_WIDTH // 2 - texto_info.get_width() // 2,
            200
        )
    )


# =========================
# UPDATE DA TELA GAME OVER
# =========================
def update_game_over():
    # Volta ao menu se pressionar SPACE
    from pgzero.keyboard import keyboard
    if keyboard.space:
        return "menu"
    return None
