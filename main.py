import pygame
from game_logic import is_adjacent, can_move, is_solved


# -----------------------------------
# LEVEL GENERATION
# -----------------------------------

def create_level(size, variant, checkpoints):
    solution = []

    for row in range(size):
        columns = range(size)

        if row % 2 == 1:
            columns = reversed(range(size))

        for col in columns:
            if variant % 2 == 1:
                col = size - 1 - col

            if variant % 4 >= 2:
                solution.append((col, row))
            else:
                solution.append((row, col))

    total = len(solution)

    positions = [
        (i * (total - 1)) // (checkpoints - 1)
        for i in range(checkpoints)
    ]

    numbers = {
        solution[position]: i + 1
        for i, position in enumerate(positions)
    }

    return {
        "size": size,
        "numbers": numbers,
        "start": solution[0],
        "end": solution[-1]
    }


levels = [
    create_level(4, 0, 3),
    create_level(4, 1, 4),
    create_level(5, 2, 4),
    create_level(5, 3, 4),
    create_level(6, 0, 4),
    create_level(6, 1, 5),
    create_level(7, 2, 5),
    create_level(7, 3, 5),
    create_level(8, 0, 6),
    create_level(8, 1, 6)
]
# HARD LEVEL - 5x5

hard_solution = [
    (2, 4), (3, 4), (4, 4), (4, 3), (4, 2),
    (4, 1), (4, 0), (3, 0), (2, 0), (1, 0),
    (0, 0), (0, 1), (1, 1), (2, 1), (3, 1),
    (3, 2), (3, 3), (2, 3), (1, 3), (1, 4),
    (0, 4), (0, 3), (0, 2), (1, 2), (2, 2)
]

hard_numbers = {
    hard_solution[0]: 1,
    hard_solution[8]: 2,
    hard_solution[16]: 3,
    hard_solution[24]: 4
}

hard_level = {
    "size": 5,
    "start": hard_solution[0],
    "end": hard_solution[-1],
    "numbers": hard_numbers
}

levels[2] = hard_level

# VERY HARD LEVEL 10

level10_path = [
    (3, 5), (3, 6), (4, 6), (4, 5),
    (4, 4), (5, 4), (6, 4), (6, 3),
    (5, 3), (4, 3), (4, 2), (4, 1),
    (3, 1), (3, 2), (3, 3), (2, 3),
    (1, 3), (0, 3), (0, 2), (0, 1),
    (0, 0), (1, 0), (1, 1), (1, 2),
    (2, 2), (2, 1), (2, 0), (3, 0),
    (4, 0), (5, 0), (6, 0), (7, 0),
    (7, 1), (6, 1), (5, 1), (5, 2),
    (6, 2), (7, 2), (7, 3), (7, 4),
    (7, 5), (7, 6), (7, 7), (6, 7),
    (6, 6), (6, 5), (5, 5), (5, 6),
    (5, 7), (4, 7), (3, 7), (2, 7),
    (1, 7), (0, 7), (0, 6), (1, 6),
    (2, 6), (2, 5), (1, 5), (0, 5),
    (0, 4), (1, 4), (2, 4), (3, 4)
]

levels[9] = {
    "size": 8,
    "start": level10_path[0],
    "end": level10_path[-1],
    "numbers": {
        level10_path[0]: 1,
        level10_path[13]: 2,
        level10_path[26]: 3,
        level10_path[39]: 4,
        level10_path[51]: 5,
        level10_path[63]: 6
    }
}

# -----------------------------------
# PYGAME SETUP
# -----------------------------------

pygame.init()

WIDTH = 700
HEIGHT = 750

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("EE103 - Zip Puzzle")

WHITE = (245, 245, 245)
BLACK = (40, 40, 40)
BLUE = (80, 150, 255)
GREEN = (100, 210, 140)
GRAY = (210, 210, 210)

font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 30)
title_font = pygame.font.Font(None, 55)

clock = pygame.time.Clock()


# -----------------------------------
# GAME STATE
# -----------------------------------

level_index = 0
level = levels[level_index]

path = []
solved = False
solved_time = 0
game_finished = False


def load_level(index):
    global level_index, level
    global path, solved, solved_time

    level_index = index
    level = levels[index]

    path = []
    solved = False
    solved_time = 0


# -----------------------------------
# GRID SETTINGS
# -----------------------------------

def grid_settings():
    size = level["size"]

    cell_size = min(90, 560 // size)

    grid_width = size * cell_size

    start_x = (WIDTH - grid_width) // 2
    start_y = (HEIGHT - grid_width) // 2

    return cell_size, start_x, start_y


# -----------------------------------
# MOUSE POSITION
# -----------------------------------

def get_cell(pos):
    cell_size, start_x, start_y = grid_settings()

    x, y = pos

    col = (x - start_x) // cell_size
    row = (y - start_y) // cell_size

    size = level["size"]

    if 0 <= row < size and 0 <= col < size:
        return (row, col)

    return None


# -----------------------------------
# PLAYER MOVEMENT
# -----------------------------------

def handle_move(pos):
    global solved, solved_time

    if solved or game_finished:
        return

    cell = get_cell(pos)

    if cell is None:
        return

    if len(path) >= 2 and cell == path[-2]:
        path.pop()

    elif can_move(path, cell, level):
        path.append(cell)

    if is_solved(path, level):
        solved = True
        solved_time = pygame.time.get_ticks()


# -----------------------------------
# DRAW GAME
# -----------------------------------

def draw_game():
    screen.fill(WHITE)

    title = title_font.render(
        "ZIP PUZZLE",
        True,
        BLACK
    )

    screen.blit(
        title,
        title.get_rect(center=(WIDTH // 2, 45))
    )

    if game_finished:
        text = title_font.render(
            "All 10 Levels Completed!",
            True,
            GREEN
        )

        screen.blit(
            text,
            text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        )

        return

    level_text = small_font.render(
        f"Level {level_index + 1} / {len(levels)}",
        True,
        BLACK
    )

    screen.blit(
        level_text,
        level_text.get_rect(center=(WIDTH // 2, 90))
    )

    cell_size, start_x, start_y = grid_settings()

    size = level["size"]

    for row in range(size):
        for col in range(size):

            x = start_x + col * cell_size
            y = start_y + row * cell_size

            cell = (row, col)

            color = WHITE

            pygame.draw.rect(
                screen,
                color,
                (x, y, cell_size, cell_size)
            )

            pygame.draw.rect(
                screen,
                BLACK,
                (x, y, cell_size, cell_size),
                2
            )

    # Draw the path
    if len(path) >= 2:

        points = []

        for row, col in path:
            x = start_x + col * cell_size + cell_size // 2
            y = start_y + row * cell_size + cell_size // 2

            points.append((x, y))

        pygame.draw.lines(
            screen,
            BLUE,
            False,
            points,
            10
        )

    # Draw numbers after the path so they remain visible
    for (row, col), number in level["numbers"].items():

        x = start_x + col * cell_size + cell_size // 2
        y = start_y + row * cell_size + cell_size // 2

        number_text = font.render(
            str(number),
            True,
            BLUE
        )

        screen.blit(
            number_text,
            number_text.get_rect(center=(x, y))
        )

    if solved:
        solved_text = font.render(
            "Solved!",
            True,
            (20,130,65)
        )

        screen.blit(
            solved_text,
            solved_text.get_rect(center=(WIDTH // 2, 125))
        )

    instruction = small_font.render(
        "Drag with mouse | Press R to restart",
        True,
        BLACK
    )

    screen.blit(
        instruction,
        instruction.get_rect(center=(WIDTH // 2, 700))
    )


# -----------------------------------
# MAIN GAME LOOP
# -----------------------------------

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:

                if game_finished:
                    game_finished = False
                    load_level(0)

                else:
                    load_level(level_index)

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:
                handle_move(event.pos)

        elif event.type == pygame.MOUSEMOTION:

            if event.buttons[0]:
                handle_move(event.pos)

    if solved:

        elapsed = pygame.time.get_ticks() - solved_time

        if elapsed >= 1500:

            if level_index < len(levels) - 1:
                load_level(level_index + 1)

            else:
                game_finished = True
                solved = False

    draw_game()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()