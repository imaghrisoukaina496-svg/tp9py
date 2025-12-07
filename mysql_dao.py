# mysql_dao.py
import mysql.connector
from mysql.connector import Error
from models import Produit, Client
from dao_interface import BoutiqueDAO


class MySQLDAO(BoutiqueDAO):
    def __init__(self, host="localhost", user="root", password="", database="boutique"):
        try:
            self.conn = mysql.connector.connect(
                host=host, user=user, password=password, database=database
            )
            self._creer_tables()
        except Error as e:
            raise RuntimeError(f"Erreur MySQL: {e}")

    def _creer_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                prix DOUBLE NOT NULL
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                email VARCHAR(255) NOT NULL UNIQUE
            )
        """)
        self.conn.commit()

    # ----- Produits -----
    def ajouter_produit(self, produit: Produit) -> int:
        cur = self.conn.cursor()
        cur.execute("INSERT INTO produits(nom, prix) VALUES (%s, %s)",
                    (produit.nom, produit.prix))
        self.conn.commit()
        return cur.lastrowid

    def lister_produits(self) -> list[Produit]:
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM produits")
        rows = cur.fetchall()
        return [Produit(r["id"], r["nom"], r["prix"]) for r in rows]

    def modifier_prix_produit(self, produit_id: int, nouveau_prix: float) -> bool:
        cur = self.conn.cursor()
        cur.execute("UPDATE produits SET prix=%s WHERE id=%s",
                    (nouveau_prix, produit_id))
        self.conn.commit()
        return cur.rowcount > 0

    # ----- Clients -----
    def ajouter_client(self, client: Client) -> int:
        cur = self.conn.cursor()
        cur.execute("INSERT INTO clients(nom, email) VALUES (%s, %s)",
                    (client.nom, client.email))
        self.conn.commit()
        return cur.lastrowid

    def lister_clients(self) -> list[Client]:
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM clients")
        rows = cur.fetchall()
        return [Client(r["id"], r["nom"], r["email"]) for r in rows]

    def rechercher_client_par_email(self, email: str) -> Client | None:
        cur = self.conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM clients WHERE email=%s", (email,))
        row = cur.fetchone()
        if row:
            return Client(row["id"], row["nom"], row["email"])
        return None

    def close(self):
        if self.conn:
            self.conn.close()
