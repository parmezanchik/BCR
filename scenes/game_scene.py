import pygame

from core.scene import Scene
from core.config import TILE_SIZE
from world.tilemap import TileMap


class GameScene(Scene):

    def on_enter(self):

        self.services.logger.log("Entered GameScene")

        self.font = pygame.font.SysFont(None, 24)

        # Load map
        self.tilemap = TileMap("assets/maps/map01.txt")

        spawn_x, spawn_y = self.tilemap.player_spawn

        self.player = pygame.Rect(
            spawn_x * TILE_SIZE,
            spawn_y * TILE_SIZE,
            TILE_SIZE - 4,
            TILE_SIZE - 4
        )

        self.speed = 220

    def handle_input(self):

        inp = self.services.input.actions

        if inp["shoot"]:
            self.services.logger.log("Player shoot (stub)")

    def update(self, dt):

        inp = self.services.input.actions

        dx = 0
        dy = 0

        if inp["left"]:
            dx -= self.speed * dt
        if inp["right"]:
            dx += self.speed * dt
        if inp["up"]:
            dy -= self.speed * dt
        if inp["down"]:
            dy += self.speed * dt

        self.move(dx, dy)

    def move(self, dx, dy):

        # X movement
        self.player.x += int(dx)

        if self.tilemap.is_blocked(self.player):
            self.player.x -= int(dx)

        # Y movement
        self.player.y += int(dy)

        if self.tilemap.is_blocked(self.player):
            self.player.y -= int(dy)

    def render(self, screen):

        screen.fill((20, 20, 24))

        self.tilemap.draw(screen)

        pygame.draw.rect(screen, (70, 200, 120), self.player)

        hud = self.font.render(
            "TileMap loaded | Arrows/WASD to move",
            True,
            (220, 220, 220)
        )

        screen.blit(hud, (10, 10))