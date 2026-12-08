class Solution:
    def reorganizeString(self, s: str) -> str:

        mp={}
        for i in range(len(s)):
            if s[i] in mp:
                mp[s[i]]+=1
            else: mp[s[i]]=1

        pq=[]

        #append in a priority queque. 
        for i, ch in enumerate(mp):
            heapq.heappush(pq,( mp[ch]*(-1), ch))
        
        #put the first element
        ans=""
        freq, top=heapq.heappop(pq)
        ans=ans+top
        freq+=1#we have putted negative val
        if freq!=0:
            heapq.heappush(pq,(freq,top))


        while len(pq)>0:
            freq, top=heapq.heappop(pq)
            if ans[-1]!=top:
                ans=ans+top
                freq+=1#we have putted negative val
                if freq!=0:
                    heapq.heappush(pq,(freq,top))
            else:
                if len(pq)==0:
                    return ""
                freqnext, nexttop=heapq.heappop(pq)
                heapq.heappush(pq,(freq,top))
                ans=ans+nexttop
                freqnext+=1#we have putted negative val
                if freqnext!=0:
                    heapq.heappush(pq,(freqnext,nexttop))

        
        return ans if len(ans)==len(s) else ""




        