from abc import ABC, abstractmethod
from .capability import TransformCapability


class Creature(ABC):
    def __init__(self, name: str, entity: str) -> None:
        self.name = name
        self.entity = entity

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return (f"{self.name} is a {self.entity} type Creature")


class Flameling(Creature):
    def attack(self) -> str:
        return ("Flameling uses Ember!")


class Pyrodon(Creature):
    def attack(self) -> str:
        return ("Pyrodon uses Flamethrower!")


class Shiftling(Creature, TransformCapability):
    def __init__(self, name: str, entity: str) -> None:
        Creature.__init__(self, name, entity)
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self.transformed:
            return "Shiftling performs a boosted strike!"
        return "Shiftling attacks normally."

    def transform(self) -> None:
        self.transformed = True
        print("Shiftling shifts into a sharper form!")

    def revert(self) -> None:
        self.transformed = False
        print("Shiftling returns to normal.")


class Morphagon(Creature, TransformCapability):
    def __init__(self, name: str, entity: str) -> None:
        Creature.__init__(self, name, entity)
        TransformCapability.__init__(self)

    def attack(self) -> str:
        if self.transformed:
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagon attacks normally."

    def transform(self) -> None:
        self.transformed = True
        print("Morphagon morphs into a dragonic battle form!")

    def revert(self) -> None:
        self.transformed = False
        print("Morphagon stabilizes its form.")
