class Solution:
    def gardenNoAdj(self, n: int, paths: list[list[int]]) -> list[int]:

        G = [[] for _ in range(n+1)]

        for u, v in paths:
            G[u].append(v)
            G[v].append(u)

        x = [0] * n

        for i in range(1, n+1):

            used = set()

            for j in G[i]:
                if x[j-1] != 0:
                    used.add(x[j-1])

            for c in range(1, 5):
                if c not in used:
                    x[i-1] = c
                    break

        return x