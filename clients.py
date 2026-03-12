from dataclasses import dataclass


@dataclass
class Client:
    nom: str
    numero: str
    points_fidelite: int = 0
