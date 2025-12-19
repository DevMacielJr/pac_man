import pygame

# =========================
# CONFIGURAÇÕES
# =========================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480

# =========================
# IMAGEM DA VITÓRIA
# =========================
win_image = pygame.image.load("images/win.png").convert_alpha()
win_image = pygame.transform.scale(win_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# =========================
# DRAW
# =========================
def draw_win(screen):
    screen.clear()

    # Fundo da tela de vitória
    screen.surface.blit(win_image, (0, 0))

    screen.draw.text(
        "Pressione ESPAÇO para voltar ao menu",
        midtop=(SCREEN_WIDTH // 2, 20),
        fontsize=28,
        color="black"
    )

# =========================
# UPDATE
# =========================
def update_win():
    pass  # NÃO trata teclado aqui
