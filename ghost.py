
import pygame
import random
from collections import deque

from settings import (
    RED, PINK, CYAN, ORANGE,
    TILE_SIZE, GHOST_SPEED,
    FRIGHTENED_COLOR
)


class Ghost:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y

        self.color = color
        self.original_color = color

        self.speed = GHOST_SPEED
        self.radius = 12

        self.path = []
        self.move_timer = 0

        self.frightened = False
        self.eaten = False

    def get_rect(self):
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2
        )

    def get_grid_position(self):
        return (
            int(self.y // TILE_SIZE),
            int(self.x // TILE_SIZE)
        )

    def set_frightened(self, state):
        self.frightened = state
        self.color = (
            FRIGHTENED_COLOR
            if state
            else self.original_color
        )

    def find_path(self, walls, player):
        start = self.get_grid_position()

        target = (
            int(player.y // TILE_SIZE),
            int(player.x // TILE_SIZE)
        )

        queue = deque([[start]])
        visited = {start}

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        while queue:
            path = queue.popleft()
            current = path[-1]

            if current == target:
                self.path = path[1:]
                return

            for dr, dc in directions:
                next_position = (
                    current[0] + dr,
                    current[1] + dc
                )

                if next_position in visited:
                    continue

                row, col = next_position

                rect = pygame.Rect(
                    col * TILE_SIZE + 4,
                    row * TILE_SIZE + 4,
                    TILE_SIZE - 8,
                    TILE_SIZE - 8
                )

                blocked = any(
                    rect.colliderect(wall)
                    for wall in walls
                )

                if not blocked:
                    visited.add(next_position)
                    queue.append(path + [next_position])

        self.path = []

    def move(self, walls, player):
        self.move_timer += 1

        if self.move_timer >= 15:
            self.find_path(walls, player)
            self.move_timer = 0

        if not self.path:
            return

        next_row, next_col = self.path[0]

        target_x = next_col * TILE_SIZE + TILE_SIZE // 2
        target_y = next_row * TILE_SIZE + TILE_SIZE // 2

        dx = target_x - self.x
        dy = target_y - self.y

        distance = (dx ** 2 + dy ** 2) ** 0.5

        if distance <= self.speed:
            self.x = target_x
            self.y = target_y
            self.path.pop(0)
        else:
            self.x += dx / distance * self.speed
            self.y += dy / distance * self.speed

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            self.color,
            (int(self.x), int(self.y)),
            self.radius
        )

        pygame.draw.rect(
            screen,
            self.color,
            (
                int(self.x - self.radius),
                int(self.y),
                self.radius * 2,
                self.radius
            )
        )

        for offset in [-4, 4]:
            pygame.draw.circle(
                screen,
                (255, 255, 255),
                (int(self.x + offset), int(self.y - 3)),
                4
            )

            pygame.draw.circle(
                screen,
                (0, 0, 0),
                (int(self.x + offset), int(self.y - 3)),
                2
            )


def create_ghosts():
    return [
        Ghost(11 * TILE_SIZE + 16, 9 * TILE_SIZE + 16, RED),
        Ghost(12 * TILE_SIZE + 16, 9 * TILE_SIZE + 16, PINK),
        Ghost(13 * TILE_SIZE + 16, 9 * TILE_SIZE + 16, CYAN),
        Ghost(14 * TILE_SIZE + 16, 9 * TILE_SIZE + 16, ORANGE)
    ]
