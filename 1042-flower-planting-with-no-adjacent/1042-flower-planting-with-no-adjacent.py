class Solution:
    def gardenNoAdj(self, n: int, paths: list[list[int]]) -> list[int]:
        # Build adjacency list (gardens are 1-indexed)
        graph = [[] for _ in range(n + 1)]
        for x, y in paths:
            graph[x].append(y)
            graph[y].append(x)

        # answer[i] holds the flower type for garden i+1
        answer = [0] * n

        for garden in range(1, n + 1):
            # Collect colors already used by neighbors
            used = {answer[nb - 1] for nb in graph[garden]}

            # Pick the first available color among 1..4
            for color in range(1, 5):
                if color not in used:
                    answer[garden - 1] = color
                    break

        return answer
        