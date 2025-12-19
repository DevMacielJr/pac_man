import pgzrun
import pygame

from telas.menu import draw_menu, update_menu, click_menu
from telas.fase1 import draw_fase1, update_fase1, hero, hero_speed
from telas.fase2 import draw_fase2, update_fase2
from telas.game_over import draw_game_over, update_game_over
from telas.win import draw_win, update_win

from telas.manual import draw_manual, update_manual
from telas.creditos import draw_creditos, update_creditos

from pgzero.keyboard import keys

# =========================
# CONFIGURAÇÕES DA JANELA
# =========================
WIDTH = 800
HEIGHT = 480
TITLE = "Pac-Man"

# =========================
# ESTADO DO JOGO
# =========================
game_state = "menu"
mouse_pos = (0, 0)

# =========================
# MOVIMENTO DO HERÓI
# =========================
hero_dx = 0
hero_dy = 0

# =========================
# EVENTOS DE MOUSE
# =========================
def on_mouse_move(pos):
    global mouse_pos
    mouse_pos = pos

def on_mouse_down(pos):
    global game_state

    # -------------------
    # Clique no menu
    # -------------------
    if game_state == "menu":
        clicked = click_menu(pos)
        if clicked == "INICIAR":
            game_state = "fase1"
        elif clicked == "MANUAL":
            game_state = "manual"
        elif clicked == "CREDITOS":
            game_state = "creditos"

    # -------------------
    # Clique na tela de game over
    # -------------------
    elif game_state == "game_over":
        resultado = update_game_over()
        if resultado == "menu":
            game_state = "menu"

    # -------------------
    # Clique no botão de mute (canto inferior direito)
    # -------------------
    # Considerando imagem de 50x50 pixels
    if WIDTH - 60 <= pos[0] <= WIDTH - 10 and HEIGHT - 60 <= pos[1] <= HEIGHT - 10:
        toggle_music()


# =========================
# TECLADO
# =========================
def on_key_down(key):
    global hero_dx, hero_dy, game_state

    if game_state in ("fase1", "fase2"):
        if key == keys.UP:
            hero_dx = 0
            hero_dy = -hero_speed
        elif key == keys.DOWN:
            hero_dx = 0
            hero_dy = hero_speed
        elif key == keys.LEFT:
            hero_dx = -hero_speed
            hero_dy = 0
        elif key == keys.RIGHT:
            hero_dx = hero_speed
            hero_dy = 0

    elif game_state == "win":
        if key == keys.SPACE:
            game_state = "menu"

    elif game_state in ("manual", "creditos"):
        if key == keys.SPACE or key == keys.ESCAPE:
            game_state = "menu"

def on_key_up(key):
    global hero_dx, hero_dy

    if key in (keys.UP, keys.DOWN, keys.LEFT, keys.RIGHT):
        hero_dx = 0
        hero_dy = 0

# =========================
# UPDATE
# =========================
def update():
    global game_state

    if game_state == "menu":
        update_menu(mouse_pos)

    elif game_state == "fase1":
        resultado = update_fase1(hero_dx, hero_dy)
        if resultado == "fase2":
            game_state = "fase2"
        elif resultado == "game_over":
            game_state = "game_over"

    elif game_state == "fase2":
        resultado = update_fase2(hero_dx, hero_dy)
        if resultado == "win":
            game_state = "win"
        elif resultado == "game_over":
            game_state = "game_over"

    elif game_state == "game_over":
        if update_game_over() == "menu":
            game_state = "menu"

    elif game_state == "win":
        update_win()

    elif game_state == "manual":
        update_manual()

    elif game_state == "creditos":
        update_creditos()

# =========================
# MÚSICA DE FUNDO
# =========================
music_muted = False  # Estado da música

pygame.mixer.init()  # Inicializa o mixer do pygame
pygame.mixer.music.load("music/bg_music.mp3")
pygame.mixer.music.set_volume(0.5)  # Volume de 0.0 a 1.0
pygame.mixer.music.play(-1)  # -1 faz a música tocar em loop

# Carrega imagens de mute/desmute
music_on_img = pygame.image.load("images/musicOn.png").convert_alpha()
music_off_img = pygame.image.load("images/musicOff.png").convert_alpha()
music_on_img = pygame.transform.scale(music_on_img, (50, 50))
music_off_img = pygame.transform.scale(music_off_img, (50, 50))

def toggle_music():
    """Alterna entre mudo e volume normal."""
    global music_muted
    if music_muted:
        pygame.mixer.music.set_volume(0.5)  # Volta o volume original
        music_muted = False
    else:
        pygame.mixer.music.set_volume(0)    # Volume 0 = mudo
        music_muted = True

# =========================
# DRAW
# =========================
def draw():
    screen.clear()

    if game_state == "menu":
        draw_menu(screen)
    elif game_state == "fase1":
        draw_fase1(screen)
    elif game_state == "fase2":
        draw_fase2(screen)
    elif game_state == "game_over":
        draw_game_over(screen)
    elif game_state == "win":
        draw_win(screen)
    elif game_state == "manual":
        draw_manual(screen)
    elif game_state == "creditos":
        draw_creditos(screen)

    # Botão de mute/desmute (canto inferior direito)
    if music_muted:
        screen.surface.blit(music_off_img, (WIDTH - 60, HEIGHT - 60))
    else:
        screen.surface.blit(music_on_img, (WIDTH - 60, HEIGHT - 60))

# =========================
# START
# =========================
pgzrun.go()
