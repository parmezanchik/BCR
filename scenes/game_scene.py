import pygame
from core.scene import Scene
from core.config import SCREEN_W, SCREEN_H

class GameScene(Scene):
    def on_enter(self):
        self.services.logger.log("Entered GameScene")
        self.font = pygame.font.SysFont(None, 24)

        # Player is a simple rectangle for now
        self.player = pygame.Rect(100, 100, 28, 28)
        self.speed = 220  # px/sec

        # Simple obstacles (placeholder for tilemap in next steps)
        self.walls = [
            pygame.Rect(300, 180, 200, 30),
            pygame.Rect(150, 380, 30, 180),
            pygame.Rect(520, 420, 260, 30),
        ]

    def handle_input(self):
        inp = self.services.input.actions

        if inp["shoot"]:
            self.services.logger.log("Player shoot (stub)")

        if inp["back"]:
            self.services.logger.log("GameScene: ESC pressed (no menu return yet)")

    def update(self, dt: float):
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

        # Move X with collision
        self.player.x += int(dx)
        self._resolve_collisions_axis(axis="x")

        # Move Y with collision
        self.player.y += int(dy)
        self._resolve_collisions_axis(axis="y")

        # Keep inside screen
        self.player.clamp_ip(pygame.Rect(0, 0, SCREEN_W, SCREEN_H))

    def _resolve_collisions_axis(self, axis: str):
        for wall in self.walls:
            if self.player.colliderect(wall):
                if axis == "x":
                    if self.player.centerx > wall.centerx:
                        self.player.left = wall.right
                    else:
                        self.player.right = wall.left
                else:  # y
                    if self.player.centery > wall.centery:
                        self.player.top = wall.bottom
                    else:
                        self.player.bottom = wall.top

    def render(self, screen):
        screen.fill((18, 18, 22))

        # Draw walls
        for w in self.walls:
            pygame.draw.rect(screen, (120, 90, 60), w)

        # Draw player
        pygame.draw.rect(screen, (80, 180, 120), self.player)

        # HUD
        hud = self.font.render("Arrows/WASD to move | Space = shoot (log)", True, (220, 220, 220))
        screen.blit(hud, (12, 10))