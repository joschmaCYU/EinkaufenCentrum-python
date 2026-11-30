"""Interface graphique (Tkinter) pour construire la fourmilière."""

import math
import tkinter as tk
from enum import Enum, auto
from typing import NamedTuple

from modele import Arete, EtatJeu, Graphe, Nid, Noeud, Nourriture
from simulation import MoteurSimulation


class Mode(Enum):
    """Ce que fait un clic dans la zone de dessin."""

    AUCUN = auto()
    NOEUD = auto()
    ARETE = auto()
    NID = auto()
    NOURRITURE = auto()


class Style(NamedTuple):
    rayon: int
    fond: str
    bordure: str
    epaisseur: int


STYLES = {
    Noeud: Style(rayon=15, fond="#6495ED", bordure="white", epaisseur=2),
    Nid: Style(rayon=18, fond="#DC143C", bordure="#FFD700", epaisseur=3),
    Nourriture: Style(rayon=17, fond="#32CD32", bordure="#006400", epaisseur=3),
}
COULEUR_SELECTION = "orange"
COULEUR_ARETE = "#D3D3D3"
COULEUR_TERRAIN = "#222222"


class VueGraphe(tk.Frame):
    def __init__(self, parent: tk.Misc, graphe: Graphe, etat: EtatJeu) -> None:
        super().__init__(parent)
        self.graphe = graphe
        self.etat = etat
        self.mode = Mode.AUCUN
        self.premier_noeud: Noeud | None = None  # début de l'arête en cours
        self.positions: dict[Noeud, tuple[int, int]] = {}
        self.cercles: dict[Noeud, int] = {}  # numéro du dessin sur le canvas
        self._construire_fenetre()
        self._actualiser_message("Choisis une action en haut")

    # ----- Construction de la fenêtre -----

    def _construire_fenetre(self) -> None:
        barre = tk.Frame(self, padx=10, pady=10)
        barre.pack(side=tk.TOP, fill=tk.X)

        actions = [
            ("Ajouter Noeud", Mode.NOEUD,
             "Clique dans la zone noire pour poser un noeud"),
            ("Ajouter Arête", Mode.ARETE,
             "Clique sur un premier noeud"),
            ("Ajouter Nid", Mode.NID,
             "Clique dans la zone noire pour poser un nid"),
            ("Ajouter Nourriture", Mode.NOURRITURE,
             "Clique dans la zone noire pour poser de la nourriture"),
        ]
        self.boutons_construction = []
        for texte, mode, message in actions:
            bouton = tk.Button(
                barre,
                text=texte,
                command=lambda m=mode, t=message: self._choisir_mode(m, t),
            )
            bouton.pack(side=tk.LEFT, padx=(0, 10))
            self.boutons_construction.append(bouton)

        self.bouton_lancer = tk.Button(
            barre, text="Lancer Simulation", command=self._lancer_simulation
        )
        self.bouton_lancer.pack(side=tk.LEFT, padx=(0, 10))

        # Sur sa propre ligne pour que le message ne soit pas coupé
        self.texte_info = tk.Label(self, anchor=tk.W, padx=10)
        self.texte_info.pack(side=tk.TOP, fill=tk.X, pady=(0, 10))

        self.terrain = tk.Canvas(self, bg=COULEUR_TERRAIN, highlightthickness=0)
        self.terrain.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        self.terrain.bind("<Button-1>", self._clic_terrain)

    # ----- Actions de l'utilisateur -----

    def _choisir_mode(self, mode: Mode, message: str) -> None:
        self.mode = mode
        self._annuler_selection()
        self._actualiser_message(message)

    def _clic_terrain(self, event: tk.Event) -> None:
        noeud_clique = self._noeud_sous(event.x, event.y)

        if noeud_clique is not None:
            if self.mode == Mode.ARETE:
                self._clic_noeud_pour_arete(noeud_clique)

        elif self.mode == Mode.NOEUD:
            self._ajouter_noeud(Noeud(), event.x, event.y)
            self._actualiser_message("Noeud ajouté")

        elif self.mode == Mode.NID:
            nid = Nid(nom_equipe=f"Equipe {len(self.graphe.nids) + 1}")
            self._ajouter_noeud(nid, event.x, event.y)
            self._actualiser_message(f"Nid ajouté ({nid.nom_equipe})")

        elif self.mode == Mode.NOURRITURE:
            self._ajouter_noeud(Nourriture(), event.x, event.y)
            self._actualiser_message("Nourriture ajoutée")

    def _clic_noeud_pour_arete(self, noeud: Noeud) -> None:
        if self.premier_noeud is None:
            self.premier_noeud = noeud
            self.terrain.itemconfig(self.cercles[noeud], outline=COULEUR_SELECTION)
            self._actualiser_message("Clique sur le deuxième noeud")

        elif noeud is not self.premier_noeud:
            self._ajouter_arete(self.premier_noeud, noeud)
            self._annuler_selection()
            self._actualiser_message(
                "Arête ajoutée ! Clique sur un noeud pour continuer"
            )

    def _lancer_simulation(self) -> None:
        self.mode = Mode.AUCUN
        self._annuler_selection()
        for bouton in [*self.boutons_construction, self.bouton_lancer]:
            bouton.config(state=tk.DISABLED)
        self.texte_info.config(text="Simulation en cours...")
        # TODO : appeler demarrer() et animer les fourmis
        MoteurSimulation(self.graphe, self.etat)

    # ----- Dessin -----

    def _ajouter_noeud(self, noeud: Noeud, x: int, y: int) -> None:
        self.graphe.ajouter_noeud(noeud)
        style = STYLES[type(noeud)]
        r = style.rayon
        self.positions[noeud] = (x, y)
        self.cercles[noeud] = self.terrain.create_oval(
            x - r, y - r, x + r, y + r,
            fill=style.fond,
            outline=style.bordure,
            width=style.epaisseur,
        )

    def _ajouter_arete(self, depart: Noeud, arrive: Noeud) -> None:
        self.graphe.ajouter_arete(Arete(depart=depart, arrive=arrive))
        trait = self.terrain.create_line(
            *self.positions[depart],
            *self.positions[arrive],
            fill=COULEUR_ARETE,
            width=2,
        )
        self.terrain.tag_lower(trait)  # les arêtes passent sous les noeuds

    def _noeud_sous(self, x: int, y: int) -> Noeud | None:
        """Renvoie le noeud dessiné à cet endroit (le plus récent d'abord)."""
        for noeud in reversed(self.graphe.noeuds):
            style = STYLES[type(noeud)]
            if math.dist((x, y), self.positions[noeud]) <= style.rayon + style.epaisseur / 2:
                return noeud
        return None

    def _annuler_selection(self) -> None:
        if self.premier_noeud is not None:
            style = STYLES[type(self.premier_noeud)]
            self.terrain.itemconfig(
                self.cercles[self.premier_noeud], outline=style.bordure
            )
            self.premier_noeud = None

    # ----- Message d'information -----

    def _texte_manquant(self) -> str:
        manques = []
        if not self.graphe.nids:
            manques.append("1 nid")
        if not self.graphe.nourritures:
            manques.append("1 nourriture")

        if manques:
            return f" (Manque : {' et '.join(manques)})"
        return " (Prêt à lancer !)"

    def _actualiser_message(self, message: str) -> None:
        """Affiche le message et active le bouton de lancement si possible."""
        pret = bool(self.graphe.nids and self.graphe.nourritures)
        self.bouton_lancer.config(state=tk.NORMAL if pret else tk.DISABLED)
        self.texte_info.config(text=message + self._texte_manquant())
