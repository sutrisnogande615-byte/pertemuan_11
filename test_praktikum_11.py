import unittest
from praktikum_11 import GraphMatrix, GraphList


class TestGraphImplementations(unittest.TestCase):
    def test_adjacency_matrix_undirected(self):
        gm = GraphMatrix(4, directed=False)
        gm.add_edge(0, 1)
        gm.add_edge(1, 2)
        self.assertTrue(gm.is_adjacent(0, 1))
        self.assertTrue(gm.is_adjacent(1, 0))  # Simetris
        self.assertFalse(gm.is_adjacent(0, 3))
        gm.remove_edge(0, 1)
        self.assertFalse(gm.is_adjacent(0, 1))

    def test_graph_list_bfs_and_dfs(self):
        gl = GraphList(directed=False)
        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri"),
        ]
        for u, v in edges:
            gl.add_edge(u, v)

        bfs_res = gl.bfs("Malang")
        dfs_res = gl.dfs("Malang")

        self.assertEqual(len(bfs_res), 5)
        self.assertEqual(len(dfs_res), 5)
        self.assertEqual(bfs_res[0], "Malang")

    def test_cycle_detection_and_shortest_path(self):
        # Graf dengan siklus
        cyclic_graph = GraphList(directed=False)
        cyclic_graph.add_edge("A", "B")
        cyclic_graph.add_edge("B", "C")
        cyclic_graph.add_edge("C", "A")
        self.assertTrue(cyclic_graph.has_cycle_undirected())

        # Graf pohon tanpa siklus
        acyclic_graph = GraphList(directed=False)
        acyclic_graph.add_edge("A", "B")
        acyclic_graph.add_edge("B", "C")
        self.assertFalse(acyclic_graph.has_cycle_undirected())
        self.assertEqual(
            acyclic_graph.shortest_path_bfs("A", "C"), ["A", "B", "C"]
        )


if __name__ == "__main__":
    unittest.main()