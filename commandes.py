from clients import Client


class Commande:
    def __init__(self, client: Client) -> None:
        self.client = client
        self.boissons = []

    def ajouter_boisson(self, boisson) -> None:
        self.boissons.append(boisson)

    def prix_total(self) -> float:
        return sum(boisson.cout() for boisson in self.boissons)

    def afficher_commande(self) -> str:
        lignes = [
            f"Client : {self.client.nom}",
            "Boissons :"
        ]

        for boisson in self.boissons:
            lignes.append(f"- {boisson.description()} : {boisson.cout():.1f}€")

        lignes.append(f"Prix total : {self.prix_total():.1f}€")
        return "\n".join(lignes)


class CommandeSurPlace(Commande):
    def afficher_commande(self) -> str:
        return "Commande sur place\n" + super().afficher_commande()


class CommandeEmporter(Commande):
    def afficher_commande(self) -> str:
        return "Commande à emporter\n" + super().afficher_commande()


class Fidelite:
    def ajouter_points(self, client: Client, montant: float) -> int:
        points = int(montant)
        client.points_fidelite += points
        return points


class CommandeFidele(Commande, Fidelite):
    def valider_commande(self) -> int:
        return self.ajouter_points(self.client, self.prix_total())
