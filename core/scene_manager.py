class SceneManager:
    def __init__(self, services):
        self.services = services
        self.current = None

    def change(self, new_scene):
        if self.current is not None:
            self.current.on_exit()
        self.current = new_scene
        self.current.on_enter()