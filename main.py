import pygame
import sys
from database import create_table, get_high_score, save_high_score

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    BLACK,
    STARTING_LIVES,
    POWER_DURATION,
    GHOST_EAT_SCORE,
    PLAYER_SPEED,
    GHOST_SPEED
)

from maze import Maze
from player import Player
from ghost import create_ghosts

from views.menu import (
    draw_main_menu,
    draw_settings,
    draw_pause,
    draw_game_over
)


pygame.init()

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption("Pac-Man Classic")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 32)


# Game state
state = "menu"

selected_menu = 0
difficulty = "normal"

score = 0
lives = STARTING_LIVES

power_active = False
power_timer = 0

maze = None
player = None
ghosts = []


# Difficulty configuration
DIFFICULTIES = {
    "easy": {
        "player": 3,
        "ghost": 1
    },
    "normal": {
        "player": 3,
        "ghost": 2
    },
    "hard": {
        "player": 3,
        "ghost": 3
    }
}


def start_game():
    global maze, player, ghosts
    global score, lives
    global power_active, power_timer

    maze = Maze()
    player = Player()
    ghosts = create_ghosts()

    score = 0
    lives = STARTING_LIVES

    power_active = False
    power_timer = 0

    # Apply difficulty
    player.speed = DIFFICULTIES[difficulty]["player"]

    for ghost in ghosts:
        ghost.speed = DIFFICULTIES[difficulty]["ghost"]


def reset_positions():
    global player, ghosts

    player = Player()
    ghosts = create_ghosts()

    player.speed = DIFFICULTIES[difficulty]["player"]

    for ghost in ghosts:
        ghost.speed = DIFFICULTIES[difficulty]["ghost"]

def finish_game(new_state):
    global state, high_score

    if score > high_score:
        save_high_score(score)
        high_score = score

    state = new_state

def update_game(dt):
    global score, lives
    global power_active, power_timer

    player.move(maze.walls)

    # Collect normal pellets
    score += maze.collect_pellet(
        player.get_rect()
    ) * 10

    # Collect power pellets
    power_collected = maze.collect_power_pellet(
        player.get_rect()
    )

    if power_collected:
        power_active = True
        power_timer = POWER_DURATION

        for ghost in ghosts:
            ghost.set_frightened(True)

    # Power timer
    if power_active:
        power_timer -= dt

        if power_timer <= 0:
            power_active = False

            for ghost in ghosts:
                ghost.set_frightened(False)

    # Ghost movement and collision
    for ghost in ghosts:
        ghost.move(maze.walls, player)

        if player.get_rect().colliderect(ghost.get_rect()):

            if ghost.frightened:
                score += GHOST_EAT_SCORE

                ghost.set_frightened(False)

                ghost.x = 12 * 32 + 16
                ghost.y = 9 * 32 + 16

                ghost.path = []

            else:
                lives -= 1

                power_active = False
                power_timer = 0

                reset_positions()

                if lives <= 0:
                    finish_game("game_over")
                    return

                break

    # Check victoryw
    if maze.get_remaining_pellets() == 0:
        finish_game("win")
        return




def draw_game():
    screen.fill(BLACK)

    maze.draw(screen)
    player.draw(screen)

    for ghost in ghosts:
        ghost.draw(screen)

    # Score
    score_text = font.render(
        f"Score: {score}",
        True,
        (255, 255, 0)
    )

    # High Score
    high_score_text = font.render(
        f"High Score: {high_score}",
        True,
        (255, 215, 0)
    )

    # Lives
    lives_text = font.render(
        f"Lives: {lives}",
        True,
        (255, 255, 255)
    )

    screen.blit(score_text, (10, 612))
    screen.blit(high_score_text, (180, 612))
    screen.blit(lives_text, (430, 612))

    # Power timer
    if power_active:
        remaining = max(0, power_timer // 1000)

        power_text = font.render(
            f"POWER: {remaining}s",
            True,
            (50, 150, 255)
        )

        screen.blit(power_text, (580, 612))


# Main loop
running = True

create_table()

high_score = get_high_score()
print("High Score:", high_score)

while running:
    dt = clock.tick(FPS)

    # Event handling
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Main menu
        if state == "menu":

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_UP:
                    selected_menu = (selected_menu - 1) % 3

                elif event.key == pygame.K_DOWN:
                    selected_menu = (selected_menu + 1) % 3

                elif event.key == pygame.K_RETURN:

                    if selected_menu == 0:
                        start_game()
                        state = "playing"

                    elif selected_menu == 1:
                        state = "settings"

                    elif selected_menu == 2:
                        running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    buttons = [
                        pygame.Rect(275, 290, 250, 55),
                        pygame.Rect(275, 365, 250, 55),
                        pygame.Rect(275, 440, 250, 55)
                    ]

                    for index, rect in enumerate(buttons):
                        if rect.collidepoint(event.pos):

                            if index == 0:
                                start_game()
                                state = "playing"

                            elif index == 1:
                                state = "settings"

                            elif index == 2:
                                running = False

        # Settings
        elif state == "settings":

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    state = "menu"

                elif event.key == pygame.K_RETURN:
                    options = ["easy", "normal", "hard"]
                    current = options.index(difficulty)

                    difficulty = options[
                        (current + 1) % len(options)
                    ]

        # Playing
        elif state == "playing":

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    state = "paused"

                elif event.key == pygame.K_r:
                    start_game()

        # Paused
        elif state == "paused":

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    state = "playing"

        # Game Over / Win
        elif state in ("game_over", "win"):

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    start_game()
                    state = "playing"

                elif event.key == pygame.K_ESCAPE:
                    state = "menu"


    # Update and drawing0000000000000000000000000000000000000000
    if state == "menu":
        draw_main_menu(screen, selected_menu)

    elif state == "settings":
        draw_settings(screen, difficulty)

    elif state == "playing":
        update_game(dt)
        draw_game()

    elif state == "paused":
        draw_game()
        draw_pause(screen)

    elif state in ("game_over", "win"):
        draw_game_over(
            screen,
            score,
            won=(state == "win")
        )

    pygame.display.flip()

pygame.quit()
sys.exit()
#anjay