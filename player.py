
import pygame
import math

from settings import YELLOW, BLACK, TILE_SIZE, PLAYER_SPEED


class Player:
    def __init__(self):
        self.x = 12 * TILE_SIZE + TILE_SIZE // 2
        self.y = 15 * TILE_SIZE + TILE_SIZE // 2

        self.radius = 12
        self.speed = PLAYER_SPEED

        self.direction = "right"

    def get_rect(self):
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2
        )

    def move(self, walls):
        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -self.speed
            self.direction = "left"

        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = self.speed
            self.direction = "right"

        elif keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = -self.speed
            self.direction = "up"

        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = self.speed
            self.direction = "down"

        self.x += dx

        if any(self.get_rect().colliderect(wall) for wall in walls):
            self.x -= dx

        self.y += dy

        if any(self.get_rect().colliderect(wall) for wall in walls):
            self.y -= dy


    def draw(self, screen):
        import math
        import pygame

        # Animasi mulut
        mouth_angle = abs(math.sin(pygame.time.get_ticks() * 0.01)) * 40

        direction_angles = {
            "right": 0,
            "down": 90,
            "left": 180,
            "up": 270
        }

        angle = direction_angles[self.direction]

        pygame.draw.circle(
            screen,
            YELLOW,
            (int(self.x), int(self.y)),
            self.radius
        )

        pygame.draw.arc(
            screen,
            BLACK,
            (
                int(self.x - self.radius),
                int(self.y - self.radius),
                self.radius * 2,
                self.radius * 2
            ),
            math.radians(angle - mouth_angle),
            math.radians(angle + mouth_angle),
            self.radius
        )

        start_angle = math.radians(angle - mouth_angle)
        end_angle = math.radians(angle + mouth_angle)

        points = [
            (self.x, self.y),
            (
                self.x + math.cos(start_angle) * self.radius,
                self.y + math.sin(start_angle) * self.radius
            ),
            (
                self.x + math.cos(end_angle) * self.radius,
                self.y + math.sin(end_angle) * self.radius
            )
        ]

        pygame.draw.polygon(screen, BLACK, points)
