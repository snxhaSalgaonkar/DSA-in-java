import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:

        pq=[]
        for x in stones:
            heapq.heappush(pq,x*(-1))#we need to take the max

        while len(pq)>1:
            y=heapq.heappop(pq)*(-1)
            x=heapq.heappop(pq)*(-1)
            if x!=y:
                heapq.heappush(pq,(y-x)*(-1))
        return 0 if len(pq)==0 else heapq.heappop(pq)*(-1)
        