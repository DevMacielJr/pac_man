from pgzero.keyboard import keys
from pgzero.actor import Actor

# =========================
# CONFIGURAÇÕES
# =========================
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480

# =========================
# IMAGEM DO MANUAL
# =========================
# Certifique-se de que o arquivo esteja em minúsculas: "images/manual.png"
manual_actor = Actor("manual")  # nome do arquivo sem extensão
manual_actor.pos = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

# =========================
# DRAW
# =========================
def draw_manual(screen):
    screen.clear()

    # Desenha a imagem do manual centralizada
    manual_actor.draw()

    # Texto de instrução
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
