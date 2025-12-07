# main.py
from models import Produit, Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


def choisir_dao():
    print("Choisir la base:")
    print("1) SQLite")
    print("2) MySQL")
    choix = input("> ")

    if choix == "1":
        return SQLiteDAO()
    elif choix == "2":
        # adapte user/password si nécessaire
        return MySQLDAO(host="localhost", user="root", password="", database="boutique")
    else:
        print("Choix invalide, SQLite par défaut.")
        return SQLiteDAO()


def menu():
    dao = choisir_dao()

    while True:
        print("\n--- MENU BOUTIQUE ---")
        print("1) Ajouter produit")
        print("2) Lister produits")
        print("3) Modifier prix produit")
        print("4) Ajouter client")
        print("5) Lister clients")
        print("6) Rechercher client par email")
        print("0) Quitter")

        choix = input("> ")

        try:
            if choix == "1":
                nom = input("Nom produit: ")
                prix = float(input("Prix: "))
                pid = dao.ajouter_produit(Produit(None, nom, prix))
                print(f"Produit ajouté avec id={pid}")

            elif choix == "2":
                produits = dao.lister_produits()
                for p in produits:
                    print(p)

            elif choix == "3":
                produit_id = int(input("ID produit: "))
                nouveau_prix = float(input("Nouveau prix: "))
                ok = dao.modifier_prix_produit(produit_id, nouveau_prix)
                print("Prix modifié." if ok else "Produit introuvable.")

            elif choix == "4":
                nom = input("Nom client: ")
                email = input("Email client: ")
                cid = dao.ajouter_client(Client(None, nom, email))
                print(f"Client ajouté avec id={cid}")

            elif choix == "5":
                clients = dao.lister_clients()
                for c in clients:
                    print(c)

            elif choix == "6":
                email = input("Email recherché: ")
                client = dao.rechercher_client_par_email(email)
                print(client if client else "Aucun client trouvé.")

            elif choix == "0":
                print("Bye!")
                dao.close()
                break

            else:
                print("Choix invalide.")

        except ValueError:
            print("Erreur: saisie numérique invalide.")
        except Exception as e:
            print(f"Erreur: {e}")


if __name__ == "__main__":
    menu()
