def solution(hauteurs: list):
    """Renvoie le nombre total de cubes d'eau retenus"""
    if not hauteurs:
        return "Erreurs, veuillez bien saisir les hauteurs dans une liste"

    n = len(hauteurs)
    h_max = max(hauteurs)
    indice_max = [i for i, val in enumerate(hauteurs) if val == h_max]

    # On suppose que les tous les bâtiments sont à la hauteur max et on obtient donc un rectangle, puis on retire les vrais cubes
    total_cube = h_max * n - sum(hauteurs)

    # On sait que l'eau se situant entre les batiments de hauteurs max ne s'ecoulera pas donc il reste a s'interesser a l'ecoulement de 
    #l'eau a gauche et a droite respectivement du premier batiment de hmax et du dernier hmax

    # On retire l'eau qui s'échappe à gauche (avant le premier max)
    plus_haut = 0
    for i in range(indice_max[0]):
        plus_haut = max(plus_haut, hauteurs[i])
        total_cube -= h_max - plus_haut

    # On retire l'eau qui s'échappe à droite (après le dernier max)
    plus_haut = 0
    for i in range(n - 1, indice_max[-1], -1):
        plus_haut = max(plus_haut, hauteurs[i])
        total_cube -= h_max - plus_haut

    return total_cube

# #EFFECTUONS LES TESTS EXIGES 
# # Exemple de l'énoncé
# print(solution([3, 0, 2, 0, 4, 1, 2]))

# # Cas limites
# print(solution([]))
# print(solution([1, 2, 3, 4]))
# print(solution([4, 3, 2, 1]))
# print(solution([2, 2, 2]))
# print(solution([3, 0, 3]))
