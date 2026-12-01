import unittest
from math import inf

from greedy_graph import dijkstra, kruskal, prim, restore_path


class TestGreedyGraph(unittest.TestCase):
    def test_minimum_spanning_tree(self):
        # MST는 다익스트라와 달리 음수 간선도 허용한다.
        edges = [(0, 1, -2), (0, 2, 5), (1, 2, 1), (1, 3, 4), (2, 3, 2)]
        for algorithm in (kruskal, prim):
            with self.subTest(algorithm=algorithm.__name__):
                total, tree = algorithm(4, edges)
                self.assertEqual(total, 1)
                self.assertEqual(len(tree), 3)
                self.assertEqual(sum(weight for _, _, weight in tree), total)
                self.assertEqual(algorithm(1, []), (0, []))

    def test_disconnected_graph_has_no_mst(self):
        for algorithm in (kruskal, prim):
            with self.subTest(algorithm=algorithm.__name__):
                with self.assertRaises(ValueError):
                    algorithm(3, [(0, 1, 1)])

    def test_dijkstra_and_path_restoration(self):
        edges = [(0, 1, 5), (0, 2, 1), (2, 1, 1), (1, 3, 0)]
        dist, prev = dijkstra(5, edges, 0)

        self.assertEqual(dist, [0, 2, 1, 2, inf])
        self.assertEqual(restore_path(dist, prev, 3), [0, 2, 1, 3])
        self.assertEqual(restore_path(dist, prev, 0), [0])
        self.assertEqual(restore_path(dist, prev, 4), [])

    def test_dijkstra_respects_edge_direction(self):
        edges = [(0, 1, 3)]
        self.assertEqual(dijkstra(2, edges, 1)[0], [inf, 0])
        self.assertEqual(dijkstra(2, edges, 1, directed=False)[0], [3, 0])

    def test_dijkstra_rejects_negative_edges_even_without_a_cycle(self):
        with self.assertRaises(ValueError):
            dijkstra(2, [(0, 1, -1)], 0)


if __name__ == "__main__":
    unittest.main()