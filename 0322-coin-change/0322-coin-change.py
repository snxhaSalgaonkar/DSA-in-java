class Solution:
    def coinChange(self, coins: list[int], amt: int) -> int:
        
        coins.sort()
        s=set()
        q=deque()
        q.append([amt,0]) #amt,level

        # dp=[]

        while len(q)>0:
            amt1, level=q.popleft()

            if amt1==0:
                return level
            
            #
            for c in coins:
                cn=amt1-c
                if cn not in s and cn>=0:
                    # dp[cn]=level+1
                    q.append([cn,level+1])
                    s.add(cn)
        return -1
                

