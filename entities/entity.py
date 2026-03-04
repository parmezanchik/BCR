import pygame


class Entity:
    """
    Base class for every object in the game world.
    Player, enemies, bullets, explosions will inherit from this.
    """

    def __init__(self, x, y, w, h):

        self.rect = pygame.Rect(x, y, w, h)

        self.velocity_x = 0
        self.velocity_y = 0

        self.alive = True

    def update(self, dt, scene):
        pass

    def draw(self, screen):
        pass