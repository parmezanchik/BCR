import pygame
from core.config import TILE_SIZE
from world.map_loader import MapLoader
from world.tile import Tile

class TileMap:

    def __init__(self, map_path):

        self.grid, self.player_spawn, self.enemy_spawns = MapLoader.load_map(map_path)

        self.height = len(self.grid)
        self.width = len(self.grid[0])

    def is_blocked(self, rect):
        """
        Checks collision with blocking tiles
        """

        start_x = rect.left // TILE_SIZE
        end_x = rect.right // TILE_SIZE

        start_y = rect.top // TILE_SIZE
        end_y = rect.bottom // TILE_SIZE

        for y in range(start_y, end_y + 1):
            for x in range(start_x, end_x + 1):

                if 0 <= y < self.height and 0 <= x < self.width:

                    tile = self.grid[y][x]

                    if tile.is_blocking:
                        return True

        return False

    def draw(self, screen):

        for y, row in enumerate(self.grid):

            for x, tile in enumerate(row):

                if tile.type == Tile.WALL:

                    rect = pygame.Rect(
                        x * TILE_SIZE,
                        y * TILE_SIZE,
                        TILE_SIZE,
                        TILE_SIZE
                    )

                    pygame.draw.rect(screen, (130, 95, 60), rect)