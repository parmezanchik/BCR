import pygame
from core.config import WINDOW_TITLE, SCREEN_W, SCREEN_H, FPS
from core.logger import Logger
from core.input import InputManager
from core.scene_manager import SceneManager
from core.resources import ResourceManager
from core.audio import AudioManager

from scenes.menu_scene import MenuScene

class Services:
    def __init__(self):
        self.logger = Logger(to_file=False)
        self.input = InputManager()
        self.resources = ResourceManager()
        self.audio = AudioManager()
        self.scene_manager = None  # set later

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)
        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        self.clock = pygame.time.Clock()

        self.services = Services()
        self.scene_manager = SceneManager(self.services)
        self.services.scene_manager = self.scene_manager

        self.scene_manager.change(MenuScene(self.services))

    def run(self):
        self.services.logger.log("Game started")
        running = True

        while running:
            dt = self.clock.tick(FPS) / 1000.0

            self.services.input.begin_frame()
            self.services.input.process_events()

            if self.services.input.actions["quit"]:
                running = False

            scene = self.scene_manager.current
            scene.handle_input()
            scene.update(dt)
            scene.render(self.screen)

            pygame.display.flip()

        self.services.logger.log("Game closed")
        pygame.quit()