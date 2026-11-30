"""Les objets de la fourmilière : noeuds, arêtes, fourmis et graphe."""

import random
from dataclasses import dataclass, field
from enum import Enum, auto
from uuid import UUID, uuid4


class EtatJeu(Enum):
    MENU = auto()
    CONSTRUCTION = auto()
    SIMULATION = auto()


class Statut(Enum):
    LIBRE = auto()
    BLOQUE = auto()


class TypeSalle(Enum):
    VIDE = auto()
    NID = auto()
    NOURRITURE = auto()


class TypeFourmi(Enum):
    GUERRIERE = auto()
    EXPLORATRICE = auto()


# eq=False : deux objets sont égaux seulement s'il s'agit du même objet.
# Cela permet aussi de les utiliser comme clés de dictionnaire.
@dataclass(eq=False, kw_only=True)
class Racine:
    """Caractéristiques communes aux noeuds et aux arêtes."""

    id: UUID = field(default_factory=uuid4)
    taux_acide: float = 0.0
    accessibilite: str = "O"
    capacite_max: int
    taux_occupation: float = 0.0
    statut: Statut = Statut.LIBRE


@dataclass(eq=False, kw_only=True)
class Noeud(Racine):
    """Une salle de la fourmilière."""

    capacite_max: int = 50
    capteur_acide: bool = False
    type_salle: TypeSalle = TypeSalle.VIDE
    aretes: list["Arete"] = field(default_factory=list, repr=False)


@dataclass(eq=False, kw_only=True)
class Nid(Noeud):
    """Le nid d'une équipe."""

    nom_equipe: str
    type_salle: TypeSalle = TypeSalle.NID


@dataclass(eq=False, kw_only=True)
class Nourriture(Noeud):
    """Une salle qui contient de la nourriture."""

    quantite: int = 100
    type_salle: TypeSalle = TypeSalle.NOURRITURE


@dataclass(eq=False, kw_only=True)
class Arete(Racine):
    """Un tunnel entre deux noeuds."""

    depart: Noeud
    arrive: Noeud
    capacite_max: int = 20
    largeur: float = 1.0
    longueur: float = 10.0
    nb_pheromones: int = 0

    def ajouter_pheromones(self, quantite: int) -> None:
        """Ajoute des phéromones (en retire si la quantité est négative)."""
        self.nb_pheromones = max(0, self.nb_pheromones + quantite)

    def autre_noeud(self, noeud: Noeud) -> Noeud:
        """Renvoie le noeud à l'autre bout de l'arête."""
        if noeud is self.depart:
            return self.arrive
        if noeud is self.arrive:
            return self.depart
        raise ValueError("Ce noeud n'appartient pas à cette arête.")


@dataclass(eq=False, kw_only=True)
class Fourmi:
    type_fourmi: TypeFourmi
    position: Noeud | Arete
    id: UUID = field(default_factory=uuid4)
    a_nourriture: bool = False

    def changer_position(self) -> Noeud | Arete:
        """Avance au hasard : d'un noeud vers une arête, ou l'inverse."""
        if isinstance(self.position, Noeud):
            # Une fourmi dans un noeud isolé ne bouge pas
            if self.position.aretes:
                self.position = random.choice(self.position.aretes)
        else:
            self.position = random.choice(
                [self.position.depart, self.position.arrive]
            )
        return self.position


class Graphe:
    """La fourmilière : ses noeuds, ses arêtes et ses fourmis."""

    def __init__(self) -> None:
        self.noeuds: list[Noeud] = []
        self.aretes: list[Arete] = []
        self.fourmis: list[Fourmi] = []

    @property
    def nids(self) -> list[Nid]:
        return [noeud for noeud in self.noeuds if isinstance(noeud, Nid)]

    @property
    def nourritures(self) -> list[Nourriture]:
        return [noeud for noeud in self.noeuds if isinstance(noeud, Nourriture)]

    def ajouter_noeud(self, noeud: Noeud) -> None:
        if noeud not in self.noeuds:
            self.noeuds.append(noeud)

    def ajouter_arete(self, arete: Arete) -> None:
        if arete not in self.aretes:
            self.aretes.append(arete)
            arete.depart.aretes.append(arete)
            arete.arrive.aretes.append(arete)

    def ajouter_fourmi(self, fourmi: Fourmi) -> None:
        if fourmi not in self.fourmis:
            self.fourmis.append(fourmi)
