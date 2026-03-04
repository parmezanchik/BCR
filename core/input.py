import pygame

class InputManager:
    """
    Converts raw pygame keys into simple action flags.
    Keep it small now; we will expand later.
    """
    def __init__(self):
        self.actions = {
            "up": False,
            "down": False,
            "left": False,
            "right": False,
            "shoot": False,
            "confirm": False,  # Enter
            "back": False,     # Esc
            "quit": False,
        }

    def begin_frame(self):
        # one-frame actions reset each frame
        self.actions["shoot"] = False
        self.actions["confirm"] = False
        self.actions["back"] = False
        self.actions["quit"] = False

    def process_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.actions["quit"] = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    self.actions["confirm"] = True
                if event.key == pygame.K_ESCAPE:
                    self.actions["back"] = True
                if event.key == pygame.K_SPACE:
                    self.actions["shoot"] = True

        keys = pygame.key.get_pressed()
        self.actions["up"] = keys[pygame.K_UP] or keys[pygame.K_w]
        self.actions["down"] = keys[pygame.K_DOWN] or keys[pygame.K_s]
        self.actions["left"] = keys[pygame.K_LEFT] or keys[pygame.K_a]
        self.actions["right"] = keys[pygame.K_RIGHT] or keys[pygame.K_d]