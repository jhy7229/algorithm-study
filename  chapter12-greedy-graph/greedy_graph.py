"""12장: 크루스칼, 프림, 다익스트라."""

from heapq import heappop, heappush
from math import inf


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        """서로 다른 집합을 합쳤으면 True, 이미 같은 집합이면 False."""
        a, b = self.find(a), self.find(b)
        if a == b:
            return False

        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True


def _check_vertex(n, v):
    if not 0 <= v < n:
        raise ValueError(f"정점 번호가 범위를 벗어났습니다: {v}")


def _checked_edges(n, edges):
    if n < 0:
        raise ValueError("정점 수는 0 이상이어야 합니다.")

    for u, v, weight in edges:
        _check_vertex(n, u)
        _check_vertex(n, v)
        yield u, v, weight


def _adjacency_list(n, edges, *, directed, nonnegative=False):
    graph = [[] for _ in range(n)]
    for u, v, weight in _checked_edges(n, edges):
        if nonnegative and weight < 0:
            raise ValueError("다익스트라는 음수 가중치를 허용하지 않습니다.")
        graph[u].append((v, weight))
        if not directed:
            graph[v].append((u, weight))
    return graph


def kruskal(n, edges):
    """무방향 그래프의 (MST 총비용, 선택한 간선 목록)을 반환한다."""
    ordered = sorted(_checked_edges(n, edges), key=lambda edge: edge[2])
    uf = UnionFind(n)
    total, tree = 0, []

    for u, v, weight in ordered:
        if uf.union(u, v):
            tree.append((u, v, weight))
            total += weight
            if len(tree) == n - 1:
                break

    if len(tree) != max(0, n - 1):
        raise ValueError("그래프가 연결되어 있지 않습니다.")
    return total, tree


def prim(n, edges, start=0):
    """무방향 그래프의 (MST 총비용, 선택한 간선 목록)을 반환한다."""
    graph = _adjacency_list(n, edges, directed=False)
    if n == 0:
        return 0, []
    _check_vertex(n, start)

    visited = [False] * n
    visited[start] = True
    heap = []
    total, tree = 0, []

    for v, weight in graph[start]:
        if not visited[v]:
            heappush(heap, (weight, start, v))

    while heap and len(tree) < n - 1:
        weight, u, v = heappop(heap)
        if visited[v]:
            continue

        visited[v] = True
        tree.append((u, v, weight))
        total += weight

        for neighbor, cost in graph[v]:
            if not visited[neighbor]:
                heappush(heap, (cost, v, neighbor))

    if len(tree) != n - 1:
        raise ValueError("그래프가 연결되어 있지 않습니다.")
    return total, tree


def dijkstra(n, edges, start, *, directed=True):
    """(최단 거리 목록, 직전 정점 목록)을 반환한다."""
    graph = _adjacency_list(n, edges, directed=directed, nonnegative=True)
    _check_vertex(n, start)

    dist = [inf] * n
    prev = [None] * n
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        distance, u = heappop(heap)
        if distance != dist[u]:
            continue  # 더 짧은 거리가 발견되기 전에 넣어 둔 항목

        for v, weight in graph[u]:
            candidate = distance + weight
            if candidate < dist[v]:
                dist[v] = candidate
                prev[v] = u
                heappush(heap, (candidate, v))

    return dist, prev


def restore_path(dist, prev, target):
    """다익스트라 결과에서 시작점부터 target까지 복원한다."""
    _check_vertex(len(dist), target)
    if dist[target] == inf:
        return []

    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return path[::-1]


if __name__ == "__main__":
    edges = [(0, 1, 2), (0, 2, 5), (1, 2, 1), (1, 3, 4), (2, 3, 2)]

    print("크루스칼:", kruskal(4, edges))
    print("프림:", prim(4, edges))

    dist, prev = dijkstra(4, edges, 0, directed=False)
    print("0번 정점에서의 최단 거리:", dist)
    print("0번 → 3번 최단 경로:", restore_path(dist, prev, 3))