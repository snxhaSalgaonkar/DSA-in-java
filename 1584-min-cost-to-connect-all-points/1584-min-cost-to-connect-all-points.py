
import heapq

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        if n == 1:
            return 0

        # DSU initialization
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

        # Create min heap containing all edges
        heap = []

        for i in range(n):
            for j in range(i + 1, n):

                dist = (abs(points[i][0] - points[j][0]) +
                        abs(points[i][1] - points[j][1]))

                heapq.heappush(heap, (dist, i, j))

        mincost = 0
        count = 0

        # Kruskal's Algorithm
        while heap and count < n - 1:

            cost, u, v = heapq.heappop(heap)

            if union(u, v):
                mincost += cost
                count += 1

        return mincost
