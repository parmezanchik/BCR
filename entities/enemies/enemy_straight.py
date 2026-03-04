import random

from entities.enemies.enemy_base import EnemyBase


class EnemyStraight(EnemyBase):

    def update(self, dt, scene):

        dx = 0
        dy = 0

        if self.direction == "left":
            dx = -self.speed * dt

        if self.direction == "right":
            dx = self.speed * dt

        if self.direction == "up":
            dy = -self.speed * dt

        if self.direction == "down":
            dy = self.speed * dt

        moved = self.try_move(dx, dy, scene)

        if not moved:
            self.change_direction()

    def change_direction(self):

        directions = ["left", "right", "up", "down"]

        directions.remove(self.direction)

        self.direction = random.choice(directions)