import pygame

from entities.entity import Entity
from entities.bullet import Bullet
from core.config import TILE_SIZE


class Player(Entity):

    def __init__(self, x, y):

        super().__init__(x, y, TILE_SIZE - 4, TILE_SIZE - 4)

        self.speed = 220
        self.color = (70, 200, 120)

        self.direction = "up"

        self.shoot_cooldown = 0
        self.shoot_delay = 0.35

        self.health = 5

    def update(self, dt, scene):

        inp = scene.services.input.actions

        dx = 0
        dy = 0

        if inp["left"]:
            dx -= self.speed * dt
            self.direction = "left"

        if inp["right"]:
            dx += self.speed * dt
            self.direction = "right"

        if inp["up"]:
            dy -= self.speed * dt
            self.direction = "up"

        if inp["down"]:
            dy += self.speed * dt
            self.direction = "down"

        self.move(dx, dy, scene)

        self.shoot_cooldown -= dt

        if inp["shoot"] and self.shoot_cooldown <= 0:

            self.shoot(scene)

            self.shoot_cooldown = self.shoot_delay

    def shoot(self, scene):

        bullet = Bullet(
            self.rect.centerx,
            self.rect.centery,
            self.direction,
            self
        )

        scene.entities.append(bullet)

        scene.services.logger.log("Player fired")

    def move(self, dx, dy, scene):

        tilemap = scene.tilemap

        self.rect.x += int(dx)

        if tilemap.is_blocked(self.rect):
            self.rect.x -= int(dx)

        self.rect.y += int(dy)

        if tilemap.is_blocked(self.rect):
            self.rect.y -= int(dy)

    def damage(self, amount, scene):

        self.health -= amount

        scene.services.logger.log(f"Player hit! HP={self.health}")

        if self.health <= 0:

            self.alive = False

            scene.services.logger.log("Player destroyed")

    def draw(self, screen):

        pygame.draw.rect(screen, self.color, self.rect)