from utils import display_graph_from_dict
from graph import ajouter_noeud, ajouter_arete 


graph_dict = {
        "A": ["B"],
        "B": [],
        "C": ["A", "B"],
        "D": ["C"],
        "E": ["D", "C"]
    }


#display_graph_from_dict(graph_dict)

graphe_test = {}


for n in ["X", "Y", "Z"]:
    ajouter_noeud(graphe_test, n)

# On ajoute des arêtes
ajouter_arete(graphe_test, "X", "Y")
ajouter_arete(graphe_test, "Y", "Z")
ajouter_arete(graphe_test, "Z", "X")

display_graph_from_dict(graphe_test)
