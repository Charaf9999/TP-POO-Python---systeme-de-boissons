from __future__ import annotations

from abc import ABC, abstractmethod


class Boisson(ABC):
    @abstractmethod
    def cout(self) -> float:
        pass

    @abstractmethod
    def description(self) -> str:
        pass

    def __add__(self, other: "Boisson") -> "Boisson":
        if not isinstance(other, Boisson):
            return NotImplemented
        return BoissonCombinee(self, other)


class Cafe(Boisson):
    def cout(self) -> float:
        return 2.0

    def description(self) -> str:
        return "Café simple"


class The(Boisson):
    def cout(self) -> float:
        return 1.5

    def description(self) -> str:
        return "Thé"


class DecorateurBoisson(Boisson):
    def __init__(self, boisson: Boisson) -> None:
        self.boisson = boisson


class Lait(DecorateurBoisson):
    def cout(self) -> float:
        return self.boisson.cout() + 0.5

    def description(self) -> str:
        return f"{self.boisson.description()}, Lait"


class Sucre(DecorateurBoisson):
    def cout(self) -> float:
        return self.boisson.cout() + 0.2

    def description(self) -> str:
        return f"{self.boisson.description()}, Sucre"


class Caramel(DecorateurBoisson):
    def cout(self) -> float:
        return self.boisson.cout() + 0.8

    def description(self) -> str:
        return f"{self.boisson.description()}, Caramel"


class BoissonCombinee(Boisson):
    def __init__(self, boisson1: Boisson, boisson2: Boisson) -> None:
        self.boisson1 = boisson1
        self.boisson2 = boisson2

    def cout(self) -> float:
        return self.boisson1.cout() + self.boisson2.cout()

    def description(self) -> str:
        return f"{self.boisson1.description()} + {self.boisson2.description()}"
