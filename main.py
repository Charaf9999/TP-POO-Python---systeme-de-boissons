from boissons import Cafe, The, Lait, Sucre, Caramel
from clients import Client
from commandes import Commande, CommandeSurPlace, CommandeEmporter, CommandeFidele


def separateur(titre: str) -> None:
    print("\n" + "=" * 50)
    print(titre)
    print("=" * 50)


# Partie 1, 2 et 3 : boissons et ingrédients
separateur("EXEMPLE 1 : BOISSON SIMPLE")
boisson1 = Cafe()
print("Description :", boisson1.description())
print("Prix :", f"{boisson1.cout():.1f}€")

separateur("EXEMPLE 2 : AJOUT D'INGRÉDIENTS")
boisson2 = Cafe()
boisson2 = Lait(boisson2)
boisson2 = Sucre(boisson2)
print("Commande :", boisson2.description())
print("Prix :", f"{boisson2.cout():.1f}€")

separateur("EXEMPLE 3 : AJOUT DE CARAMEL")
boisson3 = Caramel(The())
print("Commande :", boisson3.description())
print("Prix :", f"{boisson3.cout():.1f}€")

# Partie 4 : combinaison de boissons
separateur("EXEMPLE 4 : COMBINAISON DE BOISSONS")
menu = Cafe() + The()
print("Menu :", menu.description())
print("Prix total :", f"{menu.cout():.1f}€")

# Partie 5 : client
client = Client("Ahmed", "0600000000")

# Partie 6 et 7 : commandes
separateur("EXEMPLE 5 : COMMANDE SIMPLE")
commande = Commande(client)
commande.ajouter_boisson(Lait(Cafe()))
commande.ajouter_boisson(The())
print(commande.afficher_commande())

separateur("EXEMPLE 6 : COMMANDE SUR PLACE")
commande_sur_place = CommandeSurPlace(client)
commande_sur_place.ajouter_boisson(Sucre(Lait(Cafe())))
print(commande_sur_place.afficher_commande())

separateur("EXEMPLE 7 : COMMANDE À EMPORTER")
commande_emporter = CommandeEmporter(client)
commande_emporter.ajouter_boisson(Caramel(The()))
print(commande_emporter.afficher_commande())

separateur("EXEMPLE 8 : COMMANDE FIDÈLE")
commande_fidele = CommandeFidele(client)
commande_fidele.ajouter_boisson(Sucre(Lait(Cafe())))
commande_fidele.ajouter_boisson(Caramel(The()))
print(commande_fidele.afficher_commande())
points_gagnes = commande_fidele.valider_commande()
print(f"Points gagnés : {points_gagnes}")
print(f"Points fidélité du client après validation : {client.points_fidelite}")
