from pgzero.rect import Rect
import pygame

# =========================
# CONFIG DEBUG (REMOVER DEPOIS)
# =========================
DEBUG_BORDERS = False  # coloque False depois

# =========================
# BOTÕES DO MENU
# =========================
buttons = [
    {
        "text": "MANUAL",
        # (LOCAL, ALTURA) (BOTÃO)
        "rect": Rect((260, 365), (80, 50)),
    },
    {
        "text": "INICIAR",
        "rect": Rect((360, 365), (80, 50)),
    },
    {
        "text": "CREDITOS",
        "rect": Rect((460, 365), (80, 50)),
    }
]

hovered = None

# Fonte customizada do Pygame a partir do arquivo .ttf
pygame.font.init()
button_fontsize = 10  # ajuste do tamanho do texto
button_font_path = "C:\\Users\\Edson\\OneDrive\\Documentos\\Programar\\GitHub\\desafio\\python\\project\\outros\\BBHHegarty-Regular.ttf"
button_font = pygame.font.Font(button_font_path, button_fontsize)



# =========================
# DESENHO DO MENU
# =========================
def draw_menu(screen):
    screen.blit("iniciar", (0, 0))

    for btn in buttons:
        rect = btn["rect"]

        # Cor do texto
        text_color = (255, 255, 0) if hovered == btn["text"] else (255, 255, 255)

        if DEBUG_BORDERS:
            screen.draw.filled_rect(rect, (0, 0, 0))
            screen.draw.rect(rect, (255, 0, 0))

        # Criar a Surface do texto
        text_surface = button_font.render(btn["text"], True, text_color)
        text_rect = text_surface.get_rect(center=rect.center)

        # Desenhar o texto
        screen.surface.blit(text_surface, text_rect.topleft)


# =========================
# CLIQUE DO MENU
# =========================
def click_menu(pos):
    for btn in buttons:
        if btn["rect"].collidepoint(pos):
            return btn["text"]
    return None


# =========================
# ATUALIZA HOVER
# =========================
def update_menu(mouse_pos):
    global hovered
    hovered = None

    if mouse_pos is None:
        return

    for btn in buttons:
        if btn["rect"].collidepoint(mouse_pos):
            hovered = btn["text"]
            break