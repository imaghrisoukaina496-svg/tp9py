from abc import ABC, abstractmethod
from models import Produit, Client

class BoutiqueDAO(ABC):

    @abstractmethod
    def ajouter_produit(self, produit: Produit) -> int:
        pass

    @abstractmethod
    def lister_produits(self) -> list[Produit]:
        pass

    @abstractmethod
    def modifier_prix_produit(self, produit_id: int, nouveau_prix: float) -> bool:
        pass

    @abstractmethod
    def ajouter_client(self, client: Client) -> int:
        pass

    @abstractmethod
    def lister_clients(self) -> list[Client]:
        pass

    @abstractmethod
    def rechercher_client_par_email(self, email: str) -> Client | None:
        pass

    @abstractmethod
    def close(self):
        pass
