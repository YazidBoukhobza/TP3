
def ajouter_noeud(graphe, noeud):
    
    if noeud not in graphe:
        graphe[noeud] = []


def ajouter_arete(graphe, source, destination):
    
    if source not in graphe or destination not in graphe:
        raise ValueError(f"Un des noeuds ({source}, {destination}) n'existe pas dans le graphe.")

    if destination not in graphe[source]:
        graphe[source].append(destination)
