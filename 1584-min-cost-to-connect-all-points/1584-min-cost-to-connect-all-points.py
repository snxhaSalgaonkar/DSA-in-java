
import heapq

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)

        if n == 1:
            return 0

        visited = set()
        mincost = 0

        # (distance, point)
        heap = [(0, 0)]

        while len(visited) < n:
            cost, node = heapq.heappop(heap)

            if node in visited:
                continue

            visited.add(node)
            mincost += cost

            # Add edges from current node to unvisited nodes
            for i in range(n):
                if i not in visited:
                    dist = (abs(points[node][0] - points[i][0]) +
                            abs(points[node][1] - points[i][1]))

                    heapq.heappush(heap, (dist, i))

        return mincost
