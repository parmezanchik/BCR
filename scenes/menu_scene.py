import pygame
from core.scene import Scene
from scenes.game_scene import GameScene

class MenuScene(Scene):
    def on_enter(self):
        self.services.logger.log("Entered MenuScene")
        self.font = pygame.font.SysFont(None, 48)
        self.font_small = pygame.font.SysFont(None, 28)

    def handle_input(self):
        inp = self.services.input.actions
        if inp["confirm"]:
            self.services.logger.log("Menu: Start pressed")
            self.services.scene_manager.change(GameScene(self.services))

    def update(self, dt: float):
        pass

    def render(self, screen):
        screen.fill((10, 10, 14))
        title = self.font.render("Battle City Remake", True, (240, 240, 240))
        hint = self.font_small.render("Press ENTER to start", True, (200, 200, 200))
        hint2 = self.font_small.render("ESC to quit (window close also works)", True, (160, 160, 160))

        screen.blit(title, (screen.get_width()//2 - title.get_width()//2, 200))
        screen.blit(hint, (screen.get_width()//2 - hint.get_width()//2, 280))
        screen.blit(hint2, (screen.get_width()//2 - hint2.get_width()//2, 320))