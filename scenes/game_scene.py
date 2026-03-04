import pygame

from core.scene import Scene
from entities.enemies.enemy_factory import EnemyFactory
from world.tilemap import TileMap
from core.config import TILE_SIZE

from entities.player import Player


class GameScene(Scene):

    def on_enter(self):

        self.services.logger.log("Entered GameScene")

        self.font = pygame.font.SysFont(None, 24)

        # load map
        self.tilemap = TileMap("assets/maps/map01.txt")

        spawn_x, spawn_y = self.tilemap.player_spawn

        # create entity list FIRST
        self.entities = []

        # create player
        player = Player(
            spawn_x * TILE_SIZE,
            spawn_y * TILE_SIZE
        )

        self.entities.append(player)

        # spawn enemies
        for ex, ey in self.tilemap.enemy_spawns:
            enemy = EnemyFactory.create(
                "straight",
                ex * TILE_SIZE,
                ey * TILE_SIZE
            )

            self.entities.append(enemy)

    def handle_input(self):
        pass

    def update(self, dt):

        for entity in self.entities:

            if entity.alive:
                entity.update(dt, self)

        # remove dead entities
        self.entities = [e for e in self.entities if e.alive]

    def render(self, screen):

        screen.fill((20, 20, 24))

        self.tilemap.draw(screen)

        for entity in self.entities:
            entity.draw(screen)

        hud = self.font.render(
            "Entity system active | arrows to move",
            True,
            (220, 220, 220)
        )

        screen.blit(hud, (10, 10))
