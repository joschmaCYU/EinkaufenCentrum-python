"""Moteur de simulation (déplacements, phéromones, logique par tick)."""

from modele import EtatJeu, Fourmi, Graphe, Nid, TypeFourmi

FOURMIS_PAR_NID = 5


class MoteurSimulation:
    def __init__(self, graphe: Graphe, etat: EtatJeu) -> None:
        self.graphe = graphe
        self.etat = etat

    def demarrer(self) -> None:
        self.etat = EtatJeu.SIMULATION
        # TODO : donner la bonne équipe / couleur aux fourmis
        # TODO : faire bouger et explorer les fourmis
        #        (chance de diverger ou de rester sur le chemin)
        for nid in self.graphe.nids:
            self.faire_apparaitre_fourmis(nid)

    def faire_apparaitre_fourmis(self, nid: Nid) -> None:
        """Fait apparaître des fourmis à la position du nid."""
        for _ in range(FOURMIS_PAR_NID):
            fourmi = Fourmi(type_fourmi=TypeFourmi.EXPLORATRICE, position=nid)
            self.graphe.ajouter_fourmi(fourmi)

    def arreter(self) -> None:
        self.etat = EtatJeu.CONSTRUCTION
