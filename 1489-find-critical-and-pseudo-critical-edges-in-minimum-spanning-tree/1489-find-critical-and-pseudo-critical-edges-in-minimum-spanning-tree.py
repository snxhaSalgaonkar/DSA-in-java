
class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:

        # Store original indices
        sorted_edges = sorted(
            (w, u, v, i)
            for i, (u, v, w) in enumerate(edges)
        )

        def kruskal(skip=-1, force=-1):

            parent = list(range(n))
            rank = [0] * n

            def find(x):
                if parent[x] != x:
                    parent[x] = find(parent[x])
                return parent[x]

            def union(x, y):
                px = find(x)
                py = find(y)

                if px == py:
                    return False

                if rank[px] < rank[py]:
                    px, py = py, px

                parent[py] = px

                if rank[px] == rank[py]:
                    rank[px] += 1

                return True

            cost = 0
            count = 0

            # Force the selected edge first
            if force != -1:
                for w, u, v, i in sorted_edges:
                    if i == force:
                        union(u, v)
                        cost += w
                        count += 1
                        break

            # Normal Kruskal
            for w, u, v, i in sorted_edges:

                if i == skip or i == force:
                    continue

                if union(u, v):
                    cost += w
                    count += 1

                if count == n - 1:
                    break

            # Check whether spanning tree is possible
            if count != n - 1:
                return float('inf')

            return cost

        # Find original MST cost
        mst_cost = kruskal()

        critical = []
        pseudo_critical = []

        for w, u, v, i in sorted_edges:

            # Experiment 1: Remove edge
            if kruskal(skip=i) > mst_cost:
                critical.append(i)

            # Experiment 2: Force edge
            elif kruskal(force=i) == mst_cost:
                pseudo_critical.append(i)

        return [critical, pseudo_critical]
