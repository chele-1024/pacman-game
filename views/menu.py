
import pygame

from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BLACK,
    YELLOW,
    WHITE,
    BLUE
)


def draw_button(screen, text, rect, selected=False):
    color = YELLOW if selected else BLUE
    text_color = BLACK if selected else WHITE

    pygame.draw.rect(
        screen,
        color,
        rect,
        border_radius=10
    )

    font = pygame.font.Font(None, 32)
    label = font.render(text, True, text_color)

    screen.blit(
        label,
        label.get_rect(center=rect.center)
    )


def draw_title(screen):
    title_font = pygame.font.Font(None, 100)
    subtitle_font = pygame.font.Font(None, 28)

    title = title_font.render(
        "PAC-MAN",
        True,
        YELLOW
    )

    subtitle = subtitle_font.render(
        "CLASSIC ARCADE GAME",
        True,
        WHITE
    )

    screen.blit(
        title,
        title.get_rect(center=(SCREEN_WIDTH // 2, 160))
    )

    screen.blit(
        subtitle,
        subtitle.get_rect(center=(SCREEN_WIDTH // 2, 210))
    )


def draw_main_menu(screen, selected=0):
    screen.fill(BLACK)

    draw_title(screen)

    buttons = [
        pygame.Rect(275, 290, 250, 55),
        pygame.Rect(275, 365, 250, 55),
        pygame.Rect(275, 440, 250, 55)
    ]

    labels = ["PLAY GAME", "SETTINGS", "QUIT"]

    for index, rect in enumerate(buttons):
        draw_button(
            screen,
            labels[index],
            rect,
            selected == index
        )

    footer = pygame.font.Font(None, 22).render(
        "ARCADE CLASSIC EDITION",
        True,
        (120, 120, 120)
    )

    screen.blit(
        footer,
        footer.get_rect(
            center=(SCREEN_WIDTH // 2, 570)
        )
    )

    return buttons


def draw_settings(screen, difficulty):
    screen.fill(BLACK)

    title_font = pygame.font.Font(None, 65)
    normal_font = pygame.font.Font(None, 32)

    title = title_font.render(
        "SETTINGS",
        True,
        YELLOW
    )

    screen.blit(
        title,
        title.get_rect(center=(SCREEN_WIDTH // 2, 140))
    )

    info = [
        f"Difficulty: {difficulty.upper()}",
        "Arrow Keys / WASD : Move",
        "ESC : Pause / Resume",
        "R : Restart Game",
        "ENTER : Change Difficulty"
    ]

    for index, text in enumerate(info):
        label = normal_font.render(
            text,
            True,
            WHITE
        )

        screen.blit(
            label,
            label.get_rect(
                center=(SCREEN_WIDTH // 2, 240 + index * 55)
            )
        )

    back = normal_font.render(
        "Press ESC to go back",
        True,
        YELLOW
    )

    screen.blit(
        back,
        back.get_rect(
            center=(SCREEN_WIDTH // 2, 550)
        )
    )


def draw_pause(screen):
    overlay = pygame.Surface(
        (SCREEN_WIDTH, SCREEN_HEIGHT),
        pygame.SRCALPHA
    )

    overlay.fill((0, 0, 0, 190))
    screen.blit(overlay, (0, 0))

    font = pygame.font.Font(None, 80)
    small_font = pygame.font.Font(None, 32)

    title = font.render(
        "PAUSED",
        True,
        YELLOW
    )

    instruction = small_font.render(
        "Press ESC to Resume",
        True,
        WHITE
    )

    screen.blit(
        title,
        title.get_rect(
            center=(SCREEN_WIDTH // 2, 280)
        )
    )

    screen.blit(
        instruction,
        instruction.get_rect(
            center=(SCREEN_WIDTH // 2, 350)
        )
    )


def draw_game_over(screen, score, won=False):
    screen.fill(BLACK)

    title_font = pygame.font.Font(None, 75)
    normal_font = pygame.font.Font(None, 32)

    title = title_font.render(
        "YOU WIN!" if won else "GAME OVER",
        True,
        YELLOW
    )

    score_text = normal_font.render(
        f"Final Score: {score}",
        True,
        WHITE
    )

    restart = normal_font.render(
        "Press R to Play Again",
        True,
        WHITE
    )

    menu = normal_font.render(
        "Press ESC for Main Menu",
        True,
        YELLOW
    )

    screen.blit(
        title,
        title.get_rect(
            center=(SCREEN_WIDTH // 2, 220)
        )
    )

    screen.blit(
        score_text,
        score_text.get_rect(
            center=(SCREEN_WIDTH // 2, 310)
        )
    )

    screen.blit(
        restart,
        restart.get_rect(
            center=(SCREEN_WIDTH // 2, 390)
        )
    )

    screen.blit(
        menu,
        menu.get_rect(
            center=(SCREEN_WIDTH // 2, 445)
        )
    )
