from pgzero.keyboard import keys
import pygame

# =========================
# CONFIGURAÇÕES
# =========================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480

# =========================
# IMAGEM DOS CRÉDITOS
# =========================
creditos_image = pygame.image.load("images/creditos.png").convert_alpha()
creditos_image = pygame.transform.scale(creditos_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# =========================
# DRAW
# =========================
def draw_creditos(screen):
    screen.clear()

    screen.surface.blit(creditos_image, (0, 0))

    screen.draw.text(
        "Pressione ESPAÇO para voltar ao menu",
        center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 25),
        fontsize=24,
        color="white"
    )

# =========================
# UPDATE
# =========================
def update_creditos():
    if keys.SPACE:
        return "menu"
    return None
