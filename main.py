import pgzrun
from pgzero.keyboard import keys
from pgzero.actor import Actor
from pgzero import music

from telas.menu import draw_menu, update_menu, click_menu
from telas.fase1 import draw_fase1, update_fase1, hero, hero_speed
from telas.fase2 import draw_fase2, update_fase2
from telas.game_over import draw_game_over, update_game_over
from telas.win import draw_win, update_win
from telas.manual import draw_manual, update_manual
from telas.creditos import draw_creditos, update_creditos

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
# MÚSICA DE FUNDO
# =========================
music_muted = False  # Estado da música

# Toca a música de fundo em loop
music.play("bg_music")  # arquivo em "music/bg_music.ogg" preferencialmente

def toggle_music():
    """Alterna entre mudo e volume normal."""
    global music_muted
    if music_muted:
        music.unpause()
        music_muted = False
    else:
        music.pause()
        music_muted = True

# =========================
# Botão de mute/desmute
# =========================
# Usa Actor do PgZero
music_on_img = Actor("musicon")    # arquivo "images/musicOn.png"
music_off_img = Actor("musicoff")  # arquivo "images/musicOff.png"
music_on_img.pos = (WIDTH - 35, HEIGHT - 35)   # canto inferior direito
music_off_img.pos = (WIDTH - 35, HEIGHT - 35)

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
        music_off_img.draw()
    else:
        music_on_img.draw()

# =========================
# START
# =========================
pgzrun.go()
