class Solution:
    def reorganizeString(self, s: str) -> str:

        mp={}
        for i in range(len(s)):
            if s[i] in mp:
                mp[s[i]]+=1
            else: mp[s[i]]=1

        pq=[]

        #append in a priority queque. 
        for  ch in mp:
            heapq.heappush(pq,( mp[ch]*(-1), ch))
            
        ans=""


        while len(pq)>0:
            freq, top=heapq.heappop(pq)

            if ans and ans[-1]==top:
                if not pq:
                    return ""
                freqnext, nexttop=heapq.heappop(pq)
                heapq.heappush(pq,(freq,top))
                freq, top = freqnext, nexttop
            ans=ans+top
            freq+=1#we have putted negative val
            if freq!=0:
                heapq.heappush(pq,(freq,top))


        
        return ans if len(ans)==len(s) else ""




        