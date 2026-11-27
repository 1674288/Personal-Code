
def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    # Matriu d'adjacència (indexada de 1 a n) i vector de graus
    adj = [[False] * (n + 1) for _ in range(n + 1)]
    deg = [0] * (n + 1)

    for u, v in edges:
        adj[u][v] = True
        adj[v][u] = True
        deg[u] += 1
        deg[v] += 1

    min_degree = float("inf")

    for i in range(1, n - 1):
        # Optimització: si el grau de i és menor que 2, no pot formar cap trio
        if deg[i] < 2:
            continue
        adj_i = adj[i]
        deg_i = deg[i]

        for j in range(i + 1, n):
            if not adj_i[j] or deg[j] < 2:
                continue
            adj_j = adj[j]
            deg_ij = deg_i + deg[j]

            for k in range(j + 1, n + 1):
                if adj_i[k] and adj_j[k]:
                    # Cada node compta les 2 arestes internes del trio (3 * 2 = 6)
                    trio_deg = deg_ij + deg[k] - 6
                    if trio_deg < min_degree:
                        min_degree = trio_deg
                        # El grau mínim possible és 0; si el trobem, podem acabar
                        if min_degree == 0:
                            return 0

    return -1 if min_degree == float("inf") else int(min_degree)


if __name__ == "__main__":
    # Exemple 1 -> retorna 3
    ex1 = minTrioDegree(
        6, [[1, 2], [1, 3], [2, 3], [1, 4], [2, 5], [3, 6], [4, 5], [5, 6]]
    )
    print(f"Exemple 1: {ex1}")

    # Exemple 2 -> retorna 1
    ex2 = minTrioDegree(
        7, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 6], [6, 4], [6, 7]]
    )
    print(f"Exemple 2: {ex2}")

    # Cas sense trios -> retorna -1
    ex3 = minTrioDegree(4, [[1, 2], [2, 3], [3, 4]])
    print(f"Sense trios: {ex3}")
