class Solution:
    def rearrangeBarcodes(self, barcodes: list[int]) -> list[int]:

        mp={}
        for x in barcodes:
            if x in mp:
                mp[x]+=1
            else: mp[x]=1

        pq=[]

        #append in a priority queque. 
        for  key in mp:
            heapq.heappush(pq,( mp[key]*(-1), key))
            
        ans=[]


        while len(pq)>0:
            freq, top=heapq.heappop(pq)

            if ans and ans[-1]==top:
                # if not pq:
                #     return ""
                freqnext, nexttop=heapq.heappop(pq)
                heapq.heappush(pq,(freq,top))
                freq, top = freqnext, nexttop
            ans.append(top)
            freq+=1#we have putted negative val
            if freq!=0:
                heapq.heappush(pq,(freq,top))


        
        return ans 
        