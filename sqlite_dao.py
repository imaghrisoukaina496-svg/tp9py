import sqlite3
from models import Produit, Client
from dao_interface import BoutiqueDAO


class SQLiteDAO(BoutiqueDAO):
    def __init__(self, db_path="boutique.db"):
        try:
            self.conn = sqlite3.connect(db_path)
            self.conn.row_factory = sqlite3.Row
            self._creer_tables()
        except sqlite3.Error as e:
            raise RuntimeError(f"Erreur SQLite: {e}")

    def _creer_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL CHECK(prix >= 0)
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)
        self.conn.commit()

    # ----- Produits -----
    def ajouter_produit(self, produit: Produit) -> int:
        cur = self.conn.cursor()
        cur.execute("INSERT INTO produits(nom, prix) VALUES (?, ?)",
                    (produit.nom, produit.prix))
        self.conn.commit()
        return cur.lastrowid

    def lister_produits(self) -> list[Produit]:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM produits")
        rows = cur.fetchall()
        return [Produit(row["id"], row["nom"], row["prix"]) for row in rows]

    def modifier_prix_produit(self, produit_id: int, nouveau_prix: float) -> bool:
        cur = self.conn.cursor()
        cur.execute("UPDATE produits SET prix=? WHERE id=?", (nouveau_prix, produit_id))
        self.conn.commit()
        return cur.rowcount > 0

    # ----- Clients -----
    def ajouter_client(self, client: Client) -> int:
        cur = self.conn.cursor()
        cur.execute("INSERT INTO clients(nom, email) VALUES (?, ?)",
                    (client.nom, client.email))
        self.conn.commit()
        return cur.lastrowid

    def lister_clients(self) -> list[Client]:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM clients")
        rows = cur.fetchall()
        return [Client(row["id"], row["nom"], row["email"]) for row in rows]

    def rechercher_client_par_email(self, email: str) -> Client | None:
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM clients WHERE email=?", (email,))
        row = cur.fetchone()
        if row:
            return Client(row["id"], row["nom"], row["email"])
        return None

    def close(self):
        if self.conn:
            self.conn.close()
