class Solution:
    def longestDiverseString(self, na: int, nb: int, nc: int) -> str:
        ans=[]
        pq=[]
        if na!=0: heapq.heappush(pq,(na*(-1),"a"))
        if nb!=0: heapq.heappush(pq,(nb*(-1),"b"))
        if nc!=0: heapq.heappush(pq,(nc*(-1),"c"))

        y=""
        z=""
        while pq:
            freq, top=heapq.heappop(pq)
            if y and z and y==z and top==z :
                if len(pq)==0:
                    break
                
                nextfreq, nexttop=heapq.heappop(pq)
                heapq.heappush(pq,(freq,top))
                freq,top=nextfreq, nexttop
            ans.append(top)
            freq+=1
            y=z
            z=top
            
            if freq!=0:
                heapq.heappush(pq,(freq,top))
        return "".join(ans)



        