# EinkaufenCentrum

Simulation d'une fourmilière représentée par un graphe, en Python.

## Lancer le programme

Il faut Python 3.10 ou plus récent, avec Tkinter. Sous Ubuntu / Debian :

```bash
sudo apt install python3-tk
```

```bash
python3 main.py
```

## Utilisation

1. Poser des noeuds, au moins un nid et au moins une nourriture.
2. Relier les noeuds avec « Ajouter Arête ».
3. Cliquer sur « Lancer Simulation » (le moteur de simulation reste à écrire).

## Fichiers

| Fichier         | Rôle                                      |
| --------------- | ----------------------------------------- |
| `main.py`       | Point d'entrée                            |
| `modele.py`     | Noeuds, arêtes, fourmis et graphe         |
| `simulation.py` | Moteur de simulation                      |
| `interface.py`  | Fenêtre et dessin du graphe               |

## À faire

1. **Édition du graphe et des entités**
   - Ajouter les fourmis (bouton ou champ pour définir le nombre par équipe,
     apparition sur les nids et affichage visuel).
2. **Sauvegarde et chargement (JSON)**
   - Sauvegarder le graphe (noeuds, types, arêtes) à la fermeture ou via un bouton.
   - Charger un terrain par défaut ou sauvegardé au démarrage.
3. **Moteur de simulation**
   - Créer la boucle de simulation (avec `after` de Tkinter).
   - Déplacer les fourmis d'un noeud à l'autre via les arêtes.
   - Choisir le chemin : suivre les phéromones (X %) ou explorer au hasard (Y %)
     selon le rôle.
   - Gérer les 3 phéromones par équipe : vers le nid, vers la nourriture,
     plus de nourriture.
   - Faire évaporer les phéromones à chaque tour.
   - Gérer la faim : perte d'énergie à chaque déplacement, mort à 0,
     ravitaillement si la fourmi porte de la nourriture ou atteint son nid.
   - Créer une fourmi si le stock de nourriture du nid dépasse un seuil.
   - Gérer l'alerte : une phéromone ennemie croisée alerte et attire les guerrières.
   - Respecter la capacité maximale et l'accessibilité des noeuds et des arêtes,
     sans blocage entre fourmis.
4. **Finitions de l'interface**
   - Écran d'accueil : bouton Jouer et bouton Paramètres (taux, nombre de fourmis).
