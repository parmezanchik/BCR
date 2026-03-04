import pygame

from entities.entity import Entity


class Bullet(Entity):

    def __init__(self, x, y, direction):

        super().__init__(x, y, 6, 6)

        self.speed = 420
        self.direction = direction
        self.color = (240, 220, 80)

    def update(self, dt, scene):

        dx = 0
        dy = 0

        if self.direction == "up":
            dy = -self.speed * dt

        if self.direction == "down":
            dy = self.speed * dt

        if self.direction == "left":
            dx = -self.speed * dt

        if self.direction == "right":
            dx = self.speed * dt

        self.rect.x += int(dx)
        self.rect.y += int(dy)

        # collision with map
        if scene.tilemap.is_blocked(self.rect):

            scene.services.logger.log("Bullet hit wall")

            self.alive = False

    def draw(self, screen):

        pygame.draw.rect(screen, self.color, self.rect)