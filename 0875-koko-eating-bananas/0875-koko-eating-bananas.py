class Solution:
    def minEatingSpeed(self, piles: list[int], hour: int) -> int:
        mink=float('inf')
        n=len(piles)
        l = 1
        h = max(piles)
        while l<=h:          
            mid = (l+h)//2
            k=mid
            totalhours=0
            for i in range(n):
                totalhours+=math.ceil(piles[i]/k)
                
            if totalhours<=hour:
                #move left
                h=mid-1
                if k<mink:
                    mink=k    
            else:
                #move right
                l=mid+1
        return mink


                    
                    

            

        
        