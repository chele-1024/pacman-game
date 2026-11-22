
import pygame

from settings import TILE_SIZE, BLUE, WHITE


MAZE_MAP = [
    "#########################",
    "#.........#...#.........#",
    "#.###.###.#.#.###.###.###",
    "#...........#...........#",
    "###.#.#.#######.#.#.###.#",
    "#...#.#....#....#.#...#.#",
    "#.###.####.#.####.###.#.#",
    "#.....#.........#.....#.#",
    "#####.#.### ###.#.#####.#",
    "#####.#.##     ##.#.#####",
    "#####.#.###   ###.#.#####",
    "#.....#.........#.....#.#",
    "#.###.####.#.####.###.#.#",
    "#...#......#......#...#.#",
    "###.#.###.###.###.#.###.#",
    "#.........#...#.........#",
    "#.###.###.#.#.#.###.###.#",
    "#...#.............#...#.#",
    "#########################",
]


class Maze:
    def __init__(self):
        self.walls = []
        self.pellets = []
        self.power_pellets = []

        for row_index, row in enumerate(MAZE_MAP):
            for col_index, tile in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                if tile == "#":
                    self.walls.append(
                        pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
                    )

                elif tile == ".":
                    self.pellets.append(
                        pygame.Rect(
                            x + 13,
                            y + 13,
                            6,
                            6
                        )
                    )

        # Power pellet positions
        positions = [
            (1, 1),
            (1, 23),
            (17, 1),
            (17, 23)
        ]

        for row, col in positions:
            self.power_pellets.append(
                pygame.Rect(
                    col * TILE_SIZE + 8,
                    row * TILE_SIZE + 8,
                    16,
                    16
                )
            )

    def draw(self, screen):
        for wall in self.walls:
            pygame.draw.rect(
                screen,
                BLUE,
                wall,
                2,
                border_radius=6
            )

        for pellet in self.pellets:
            pygame.draw.circle(
                screen,
                WHITE,
                pellet.center,
                3
            )

        for pellet in self.power_pellets:
            pygame.draw.circle(
                screen,
                WHITE,
                pellet.center,
                8
            )

    def collect_pellet(self, player_rect):
        collected = []

        for pellet in self.pellets:
            if player_rect.colliderect(pellet):
                collected.append(pellet)

        for pellet in collected:
            self.pellets.remove(pellet)

        return len(collected)

    def collect_power_pellet(self, player_rect):
        collected = []

        for pellet in self.power_pellets:
            if player_rect.colliderect(pellet):
                collected.append(pellet)

        for pellet in collected:
            self.power_pellets.remove(pellet)

        return len(collected)

    def get_remaining_pellets(self):
        return len(self.pellets) + len(self.power_pellets)
