from entities.entity import Entity
from core.config import TILE_SIZE


class EnemyBase(Entity):

    def __init__(self, x, y):

        super().__init__(x, y, TILE_SIZE - 4, TILE_SIZE - 4)

        self.speed = 120
        self.direction = "left"
        self.color = (200, 70, 70)

        self.health = 2

    def try_move(self, dx, dy, scene):

        tilemap = scene.tilemap

        self.rect.x += int(dx)

        if tilemap.is_blocked(self.rect):
            self.rect.x -= int(dx)
            return False

        self.rect.y += int(dy)

        if tilemap.is_blocked(self.rect):
            self.rect.y -= int(dy)
            return False

        return True

    def damage(self, amount, scene):

        self.health -= amount

        scene.services.logger.log("Enemy hit")

        if self.health <= 0:

            self.alive = False

            scene.services.logger.log("Enemy destroyed")

    def draw(self, screen):

        import pygame
        pygame.draw.rect(screen, self.color, self.rect)