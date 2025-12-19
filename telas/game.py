from pgzero.actor import Actor
from pgzero.rect import Rect

TILE = 32

MAP = [
    "####################",
    "#........##........#",
    "#.####.###..###.####.#",
    "#P.................#",
    "#.####.##.####.####.#",
    "#........##........#",
    "####################"
]

pacman = Actor("pacman")
pacman.speed = 4


def find_pacman():
    for row, line in enumerate(MAP):
        for col, char in enumerate(line):
            if char == "P":
                return (
                    col * TILE + TILE // 2,
                    row * TILE + TILE // 2
                )


pacman.pos = find_pacman()


def is_wall(x, y):
    col = int(x // TILE)
    row = int(y // TILE)

    if row < 0 or col < 0:
        return True

    try:
        return MAP[row][col] == "#"
    except IndexError:
        return True


def move_pacman(dx, dy):
    new_x = pacman.x + dx
    new_y = pacman.y + dy

    if not is_wall(new_x, pacman.y):
        pacman.x = new_x
    if not is_wall(pacman.x, new_y):
        pacman.y = new_y


def update_game():
    dx = dy = 0

    if keyboard.left:
        dx = -pacman.speed
    elif keyboard.right:
        dx = pacman.speed
    elif keyboard.up:
        dy = -pacman.speed
    elif keyboard.down:
        dy = pacman.speed

    move_pacman(dx, dy)


def draw_map(screen):
    for row, line in enumerate(MAP):
        for col, char in enumerate(line):
            x = col * TILE
            y = row * TILE

            if char == "#":
                screen.draw.filled_rect(
                    Rect((x, y), (TILE, TILE)),
                    (0, 0, 255)
                )


def draw_game(screen):
    draw_map(screen)
    pacman.draw()
