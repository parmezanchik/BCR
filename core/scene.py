from abc import ABC, abstractmethod

class Scene(ABC):
    def __init__(self, services):
        self.services = services  # access input/logger/resources/etc.

    def on_enter(self): ...
    def on_exit(self): ...

    @abstractmethod
    def handle_input(self): ...

    @abstractmethod
    def update(self, dt: float): ...

    @abstractmethod
    def render(self, screen): ...