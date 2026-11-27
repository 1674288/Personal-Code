class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        self._adj = {}
        self._num_edges = 0

        if ln is not None:
            for v in ln:
                self.insert_vertex(v)

        if lv is not None:
            if lp is not None:
                for (u, v), p in zip(lv, lp):
                    self.insert_edge(u, v, p)
            else:
                for u, v in lv:
                    self.insert_edge(u, v)

    def insert_vertex(self, x) -> None:
        if x not in self._adj:
            self._adj[x] = {}

    def insert_edge(self, n1, n2, p=1) -> None:
        if n2 not in self._adj[n1]:
            self._num_edges += 1
        self._adj[n1][n2] = p
        self._adj[n2][n1] = p

    def remove_edge(self, n1, n2) -> None:
        if n1 in self._adj and n2 in self._adj[n1]:
            del self._adj[n1][n2]
            del self._adj[n2][n1]
            self._num_edges -= 1

    def remove_vertex(self, x) -> None:
        if x in self._adj:
            neighbors = self._adj[x]
            for neighbor in neighbors:
                del self._adj[neighbor][x]
            self._num_edges -= len(neighbors)
            del self._adj[x]

    def has_edge(self, n1, n2) -> bool:
        return n1 in self._adj and n2 in self._adj[n1]

    def weight(self, n1, n2):
        if n1 in self._adj:
            return self._adj[n1].get(n2, None)
        return None

    def degree(self, x) -> int:
        return len(self._adj[x])

    def num_vertices(self) -> int:
        return len(self._adj)

    def num_edges(self) -> int:
        return self._num_edges

    def vertices(self):
        return iter(self._adj.keys())

    def edges(self, x):
        return iter(self._adj[x].keys())


if __name__ == "__main__":
    g = GrafHash(
        ["Sants Est.", "Pl. Sants", "Hostafr."],
        [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
        [1585, 511],
    )
    assert g.has_edge("Pl. Sants", "Sants Est.") is True
    assert g.weight("Sants Est.", "Pl. Sants") == 1585
    assert g.degree("Pl. Sants") == 2

    g.insert_vertex("Esp.")
    g.insert_edge("Hostafr.", "Esp.")  # sin peso: peso 1
    assert g.weight("Esp.", "Hostafr.") == 1
    assert g.num_edges() == 3
    assert sorted(g.edges("Hostafr.")) == ["Esp.", "Pl. Sants"]

    g.remove_vertex("Pl. Sants")
    assert g.has_edge("Sants Est.", "Pl. Sants") is False
    assert g.num_edges() == 1
    assert g.degree("Sants Est.") == 0
    assert sorted(g.vertices()) == ["Esp.", "Hostafr.", "Sants Est."]
    print("Tots els tests de l'exemple han passat correctament!")
