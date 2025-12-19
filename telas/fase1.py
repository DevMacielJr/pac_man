from pgzero.actor import Actor
from pgzero.rect import Rect
from pgzero.keyboard import keys
import random
import pygame


# ===========================================================================================================================================================

# CONFIGURAÇÕES
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480

# ===========================================================================================================================================================

# HERÓI
hero_speed = 4
hero_sprites = ["hero_idle_0", "hero_walk_0", "hero_walk_1"]


hero_lives = 3
MAX_LIVES = 3
invencivel_timer = 0

hero_lives <= 0

vida_img = pygame.image.load("images/vida.png").convert_alpha()
perda_img = pygame.image.load("images/perda.png").convert_alpha()
vida_img = pygame.transform.scale(vida_img, (24, 24))
perda_img = pygame.transform.scale(perda_img, (24, 24))


# ===========================================================================================================================================================

def load_sprite(name, scale=0.3): # Função para carregar e redimensionar
    surf = pygame.image.load(f"images/{name}.png").convert_alpha()
    w = int(surf.get_width() * scale)
    h = int(surf.get_height() * scale)
    return pygame.transform.scale(surf, (w, h))

hero_images = {name: load_sprite(name, 0.3) for name in hero_sprites} # Dicionário com todas as imagens redimensionadas

def create_actor(sprite_name, pos): # Função para criar Actor já redimensionado corretamente
    actor = Actor(sprite_name, pos=pos)
    actor._surf = hero_images[sprite_name]
    actor._orig_surf = hero_images[sprite_name]
    actor.width = actor._surf.get_width()
    actor.height = actor._surf.get_height()
    return actor

hero = create_actor("hero_idle_0", pos=(100, 100))

# ===========================================================================================================================================================

# INIMIGO
enemy_speed = 0.5
enemy_sprites = ["enemy_idle_0", "enemy_walk_0"]
enemy_images = {name: load_sprite(name, 0.3) for name in enemy_sprites}

enemies = []
enemy_dirs = []
enemy_states = []  # "patrulha" ou "perseguindo"


enemy_positions = [
    (600, 100),
    (420, 400),
    (550, 200),
]

for pos in enemy_positions:
    e = Actor("enemy_idle_0", pos=pos)
    e._surf = enemy_images["enemy_idle_0"]
    e._orig_surf = enemy_images["enemy_idle_0"]
    e.width = e._surf.get_width()
    e.height = e._surf.get_height()

    enemies.append(e)
    enemy_dirs.append((-enemy_speed, 0))
    enemy_states.append("patrulha")


def alinhado_na_grade(actor):
    return actor.x % 40 == 20 and actor.y % 40 == 20

# ===========================================================================================================================================================

# LABIRINTO
walls = []

border_image = pygame.image.load("images/borda.png").convert_alpha() # Carrega a imagem da borda e redimensiona
border_image = pygame.transform.scale(border_image, (40, 40))  # tamanho do bloco

def add_wall(x, y): # Função para adicionar uma parede
    wall = Actor("borda.png", anchor=(0, 0), pos=(x, y))
    wall._surf = border_image
    wall._orig_surf = border_image
    wall.width = 40
    wall.height = 40
    
    wall._rect = Rect(x, y, 40, 40) # ADICIONE ESTA LINHA ABAIXO:
    walls.append(wall)

# ===========================================================================================================================================================

# Bordas externas
for x in range(0, SCREEN_WIDTH, 40): # Loop horizontal: cria blocos no topo e na base
    add_wall(x, 0)
    add_wall(x, SCREEN_HEIGHT - 40)


for y in range(40, SCREEN_HEIGHT - 40, 40): # Loop vertical: cria blocos na esquerda e na direita
    add_wall(0, y)
    add_wall(SCREEN_WIDTH - 40, y)

# ===========================================================================================================================================================

# LABIRINTO INTERNO
block_image = pygame.image.load("images/bloco.png").convert_alpha() # Carrega a imagem do bloco interno e redimensiona
block_image = pygame.transform.scale(block_image, (40, 40))  # tamanho do bloco

def add_block(x, y): # Função para adicionar um bloco interno
    block = Actor("bloco.png", anchor=(0, 0), pos=(x, y))
    block._surf = block_image
    block._orig_surf = block_image
    block.width = 40
    block.height = 40
    # ADICIONE ESTA LINHA ABAIXO:
    block._rect = Rect(x, y, 40, 40)
    walls.append(block)

# ===========================================================================================================================================================

# Blocos internos
internal_blocks = [
    (80, 80), (120, 80), (160, 80),
    (80, 120), (120, 120), (160, 120),

    (600, 80), (640, 80), (680, 80),
    (600, 120), (640, 120), (680, 120),

    (320, 80), (360, 80), (400, 80), (440, 80), (480, 80),
    (400, 120), (400, 160),

    (80, 200), (120, 200), (160, 200),
    (600, 200), (640, 200), (680, 200),

    (320, 240), (360, 240), (440, 240), (480, 240),
    (320, 280), (480, 280),
    (320, 320), (360, 320), (400, 320), (440, 320), (480, 320),

    (80, 360), (120, 360), (160, 360), (200, 360),
    (560, 360), (600, 360), (640, 360), (680, 360),

    (400, 400)
]

for x, y in internal_blocks:
    add_block(x, y)

# ===========================================================================================================================================================

# CONFIGURAÇÃO DA PORTA
# Carrega as imagens da porta
porta_aberta_img = pygame.image.load("images/porta_aberta.png").convert_alpha()
porta_fechada_img = pygame.image.load("images/porta_fechada.png").convert_alpha()

# Redimensiona para o tamanho do herói
w, h = hero.width, hero.height
porta_aberta_img = pygame.transform.scale(porta_aberta_img, (w, h))
porta_fechada_img = pygame.transform.scale(porta_fechada_img, (w, h))

# Cria Actor da porta com imagem redimensionada
porta = Actor("porta_aberta")  # nome qualquer
porta._surf = porta_aberta_img
porta._orig_surf = porta_aberta_img
porta.width = w
porta.height = h

# Define posição inicial (livre de blocos)
porta.pos = (SCREEN_WIDTH - 80, SCREEN_HEIGHT - 80)
for wall in walls:  # Ajusta caso colida com algum bloco
    wall_rect = Rect(wall.left, wall.top, wall.width, wall.height)
    porta_rect = Rect(porta.left, porta.top, porta.width, porta.height)
    if porta_rect.colliderect(wall_rect):
        porta.pos = (SCREEN_WIDTH - 48, SCREEN_HEIGHT - 48)  # novo local livre

# ATUALIZAÇÃO DA PORTA
def update_porta():
    global porta

    # Troca para porta fechada quando todas as gemas forem coletadas
    if gemas_coletadas >= total_gemas:
        porta._surf = porta_fechada_img
        porta._orig_surf = porta_fechada_img

    # Cria Rects para colisão
    hero_rect = Rect(hero.left, hero.top, hero.width, hero.height)
    porta_rect = Rect(porta.left - porta.width / 2, porta.top - porta.height / 2, porta.width, porta.height)

    # Verifica colisão somente se porta fechada
    if gemas_coletadas >= total_gemas and hero_rect.colliderect(porta_rect):
        return "fase2"

    return None

# DESENHO DA PORTA
def draw_porta():
    porta.draw()


# ===========================================================================================================================================================
# GEMAS
gemas = []

gemas_coletadas = 0
total_gemas = 135

def load_gema():
    surf = pygame.image.load("images/gema.png").convert_alpha()
    return pygame.transform.scale(surf, (20, 20))

gema_image = load_gema()

def gerar_gemas():
    for x in range(40, SCREEN_WIDTH - 40, 40):
        for y in range(40, SCREEN_HEIGHT - 40, 40):
            ocupado = False
            for wall in walls:
                # CORREÇÃO: usa Rect para garantir que não gere gema em bloco
                if Rect(x, y, 40, 40).colliderect(wall._rect):
                    ocupado = True
                    break

            if not ocupado:
                gema = Actor("gema.png", anchor=(0, 0), pos=(x + 10, y + 10))
                gema._surf = gema_image
                gemas.append(gema)

gerar_gemas()

def coletar_gema(hero, gemas):

    global gemas_coletadas
    for gema in gemas[:]:  # iterar sobre cópia da lista
        # Use colliderect do Actor diretamente
        if hero.colliderect(gema):
            gemas_coletadas += 1
            gemas.remove(gema)

# ===========================================================================================================================================================

# DESENHO
def draw_fase1(screen):
    screen.fill((0, 0, 0))

    for wall in walls:
        wall.draw()

    for gema in gemas:
        gema.draw()

    hero.draw()

    for enemy in enemies:
        enemy.draw()

        # HUD - VIDAS DO HERÓI
    for i in range(MAX_LIVES):
        if i < hero_lives:
            screen.blit(vida_img, (10 + i * 30, 10))
        else:
            screen.blit(perda_img, (10 + i * 30, 10))

        # fonte pequena para contador (crie uma no início de fase1.py)
    pygame.font.init()
    font_small = pygame.font.Font("outros/BBHHegarty-Regular.ttf", 24)

    # dentro de draw_fase1(screen), depois de desenhar tudo
    contador_texto = font_small.render(
        f"Gemas: {gemas_coletadas}/{total_gemas}", True, (0, 255, 0)  # verde
    )

    # posição no canto superior direito
    x_pos = SCREEN_WIDTH - contador_texto.get_width() - 10
    y_pos = 10
    screen.surface.blit(contador_texto, (x_pos, y_pos))

    draw_porta()

# ===========================================================================================================================================================

# UPDATE
def update_fase1(hero_dx=0, hero_dy=0, move_sprite=None):

    # HEROI:

    # 1. Salva a posição antes de tentar mover
    old_x = hero.x
    old_y = hero.y

    # 2. Aplica o movimento
    hero.x += hero_dx
    hero.y += hero_dy

    coletar_gema(hero, gemas)

    # 3. HITBOX DE PAREDE
    hero_hitbox = Rect( # Usamos 0.2 (20%) de margem nas laterais e 0.4 (40%) no topo para compensar a cabeça
        hero.left + (hero.width * 0.2), 
        hero.top + (hero.height * 0.4), 
        hero.width * 0.6, 
        hero.height * 0.5
    )
    
    for wall in walls:
        wall._rect.topleft = wall.pos 
        if hero_hitbox.colliderect(wall._rect):
            hero.x = old_x
            hero.y = old_y
            break

    # 4. HITBOX DE COLETA
    escala_hitbox = 0.01  # 0.2 significa que a hitbox tem apenas 20% do tamanho do boneco

    margem_w = (hero.width * (1 - escala_hitbox)) / 2
    margem_h = (hero.height * (1 - escala_hitbox)) / 2
    
    hitbox_coleta = Rect(
        hero.left + margem_w,
        hero.top + margem_h,
        hero.width * escala_hitbox,
        hero.height * escala_hitbox
    )
    
    for gema in gemas[:]:
        gema._rect.topleft = gema.pos
        if hitbox_coleta.colliderect(gema._rect):
            gemas.remove(gema)

    # 5. RESTANTE DO CÓDIGO (SPRITES E BORDAS)
    if move_sprite:
        hero._surf = hero_images[move_sprite]
    else:
        hero._surf = hero_images["hero_idle_0"]
    
    hero._orig_surf = hero._surf
    hero.width = hero._surf.get_width()
    hero.height = hero._surf.get_height()

    TOP_MARGIN, BOTTOM_MARGIN = 22, 40
    LEFT_MARGIN, RIGHT_MARGIN = 27, 25

    hero.left = max(LEFT_MARGIN, hero.left)
    hero.right = min(SCREEN_WIDTH - RIGHT_MARGIN, hero.right)
    hero.top = max(TOP_MARGIN, hero.top)
    hero.bottom = min(SCREEN_HEIGHT - BOTTOM_MARGIN, hero.bottom)



    # INIMIGO:

    global hero_lives, invencivel_timer

    if invencivel_timer > 0:
        invencivel_timer -= 1

    for i, enemy in enumerate(enemies):
        dx, dy = enemy_dirs[i]

    for enemy in enemies:
        if hero.colliderect(enemy):
            if invencivel_timer == 0:
                hero_lives -= 1
                invencivel_timer = 60  # 1 segundo de invencibilidade

                if hero_lives <= 0:
                    return "game_over"


        # -------------------
        # DISTÂNCIA ATÉ O HERÓI
        dist = abs(enemy.x - hero.x) + abs(enemy.y - hero.y)

        if dist < 200:
            enemy_states[i] = "perseguindo"
        else:
            enemy_states[i] = "patrulha"

        # -------------------
        # MOVIMENTO
        old_ex, old_ey = enemy.x, enemy.y

        if enemy_states[i] == "perseguindo":
            # escolhe direção que aproxima do herói
            direcoes = [
                ( enemy_speed, 0),
                (-enemy_speed, 0),
                (0,  enemy_speed),
                (0, -enemy_speed)
            ]

            melhor_dx, melhor_dy = dx, dy
            menor_dist = dist

            for ndx, ndy in direcoes:
                teste_rect = Rect(
                    enemy.left + ndx + enemy.width * 0.2,
                    enemy.top  + ndy + enemy.height * 0.2,
                    enemy.width * 0.6,
                    enemy.height * 0.6
                )

                bloqueado = False
                for wall in walls:
                    if teste_rect.colliderect(wall._rect):
                        bloqueado = True
                        break

                if not bloqueado:
                    nova_dist = abs((enemy.x + ndx) - hero.x) + abs((enemy.y + ndy) - hero.y)
                    if nova_dist < menor_dist:
                        menor_dist = nova_dist
                        melhor_dx, melhor_dy = ndx, ndy

            enemy_dirs[i] = (melhor_dx, melhor_dy)

        # aplica movimento
        dx, dy = enemy_dirs[i]
        enemy.x += dx
        enemy.y += dy

        # -------------------
        # COLISÃO COM PAREDE
        enemy_hitbox = Rect(
            enemy.left + enemy.width * 0.2,
            enemy.top  + enemy.height * 0.2,
            enemy.width * 0.6,
            enemy.height * 0.6
        )

        for wall in walls:
            if enemy_hitbox.colliderect(wall._rect):
                enemy.x = old_ex
                enemy.y = old_ey

                # muda direção aleatória
                enemy_dirs[i] = random.choice([
                    ( enemy_speed, 0),
                    (-enemy_speed, 0),
                    (0,  enemy_speed),
                    (0, -enemy_speed)
                ])
                break

        # -------------------
        # DANO NO HERÓI
        if invencivel_timer == 0:
            hero_hitbox = Rect(
                hero.left + hero.width * 0.25,
                hero.top  + hero.height * 0.4,
                hero.width * 0.5,
                hero.height * 0.4
            )

            if enemy_hitbox.colliderect(hero_hitbox):
                hero_lives -= 1
                invencivel_timer = 60  # 1 segundo
                print("VIDAS:", hero_lives)

                # empurra o herói
                hero.x -= dx * 5
                hero.y -= dy * 5

                if hero_lives <= 0:
                    print("GAME OVER")

# ===========================================================================================================================================================
    
    # CHECA COLISÃO COM PORTA
    resultado_porta = update_porta()
    if resultado_porta == "fase2":
        return "fase2"




# ===========================================================================================================================================================

    # LIMITE DAS BORDAS
    TOP_MARGIN = 22
    BOTTOM_MARGIN = 40
    LEFT_MARGIN = 27
    RIGHT_MARGIN = 25

    hero.left = max(LEFT_MARGIN, hero.left)
    hero.right = min(SCREEN_WIDTH - RIGHT_MARGIN, hero.right)
    hero.top = max(TOP_MARGIN, hero.top)
    hero.bottom = min(SCREEN_HEIGHT - BOTTOM_MARGIN, hero.bottom)

    # Movimento do inimigo
    old_ex = enemy.x
    old_ey = enemy.y

    for wall in walls:
        if enemy.colliderect(wall):
            enemy.x = old_ex
            enemy.y = old_ey
            break

    enemy.width = enemy._surf.get_width()
    enemy.height = enemy._surf.get_height()

    enemy.left = max(LEFT_MARGIN, enemy.left)
    enemy.right = min(SCREEN_WIDTH - RIGHT_MARGIN, enemy.right)
    enemy.top = max(TOP_MARGIN, enemy.top)
    enemy.bottom = min(SCREEN_HEIGHT - BOTTOM_MARGIN, enemy.bottom)
