from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        moves = [[-1, 0], [0, -1], [1, 0], [0, 1]]
        m, n = len(grid), len(grid[0])

        q = deque()
        fresh = 0

        # Multi-source setup: enqueue ALL rotten oranges, count fresh ones
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        minutes = 0

        # Process one whole level (= one minute) per outer iteration
        while q and fresh > 0:
            for _ in range(len(q)):
                a, b = q.popleft()
                for i, j in moves:
                    r, c = a + i, b + j
                    if 0 <= r < m and 0 <= c < n and grid[r][c] == 1:
                        grid[r][c] = 2
                        fresh -= 1
                        q.append((r, c))
            minutes += 1

        return minutes if fresh == 0 else -1