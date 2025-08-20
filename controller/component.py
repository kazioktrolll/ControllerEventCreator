from abc import ABC


class Component(ABC):
    def __init__(self, name: str) -> None:
        self.name = name
        self.disabled = False
