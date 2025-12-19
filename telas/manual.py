from pgzero.keyboard import keys
import pygame

# =========================
# CONFIGURAÇÕES
# =========================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480

# =========================
# IMAGEM DO MANUAL
# =========================
manual_image = pygame.image.load("images/manual.png").convert_alpha()
manual_image = pygame.transform.scale(manual_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# =========================
# DRAW
# =========================
def draw_manual(screen):
    screen.clear()

    screen.surface.blit(manual_image, (0, 0))

    screen.draw.text(
        "Pressione ESPAÇO para voltar ao menu",
        center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 25),
        fontsize=24,
        color="white"
    )

# =========================
# UPDATE
# =========================
def update_manual():
    if keys.SPACE:
        return "menu"
    return None
