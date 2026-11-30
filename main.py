"""Point d'entrée de la simulation de fourmilière."""

import tkinter as tk

from interface import VueGraphe
from modele import EtatJeu, Graphe


def main() -> None:
    fenetre = tk.Tk()
    fenetre.title("Simulation Fourmilière")
    fenetre.geometry("900x600")

    vue = VueGraphe(fenetre, Graphe(), EtatJeu.MENU)
    vue.pack(fill=tk.BOTH, expand=True)

    fenetre.mainloop()


if __name__ == "__main__":
    main()
