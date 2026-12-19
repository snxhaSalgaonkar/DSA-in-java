class DSU:
    def __init__(self, n):
        self.parent = [i for i in range(n + 1)]
        self.rank = [0] * (n + 1)
        self.components = n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return False

        if self.rank[pu] < self.rank[pv]:
            pu, pv = pv, pu

        self.parent[pv] = pu

        if self.rank[pu] == self.rank[pv]:
            self.rank[pu] += 1

        self.components -= 1
        return True


class Solution:
    def maxNumEdgesToRemove(self, n: int, edges: list[list[int]]) -> int:

        alice = DSU(n)
        bob = DSU(n)

        removable = 0

        # Step 1: Process Type 3 edges
        for t, u, v in edges:
            if t == 3:
                a = alice.union(u, v)
                b = bob.union(u, v)

                if not a and not b:
                    removable += 1

        # Step 2: Process Type 1 edges (Alice)
        for t, u, v in edges:
            if t == 1:
                if not alice.union(u, v):
                    removable += 1

        # Step 3: Process Type 2 edges (Bob)
        for t, u, v in edges:
            if t == 2:
                if not bob.union(u, v):
                    removable += 1

        # Step 4: Check connectivity
        if alice.components != 1 or bob.components != 1:
            return -1

        return removable