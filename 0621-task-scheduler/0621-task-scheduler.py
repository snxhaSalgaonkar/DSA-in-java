
import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:

        mp = Counter(tasks)

        pq = [-freq for freq in mp.values()]
        heapq.heapify(pq)

        q = deque()
        current = 0

        while pq or q:

            current += 1

            if pq:
                freq = heapq.heappop(pq)
                freq += 1

                if freq != 0:
                    q.append((freq, current + n))

            if q and q[0][1] == current:
                freq, time = q.popleft()
                heapq.heappush(pq, freq)

        return current
