from collections import deque
class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        
        cost=[[-1]*(n) for _ in range(m)]
        cost[0][0]=0

        dq=deque()
        dq.append([0,0])

        moves=[[0,1,1],[0,-1,2],[1,0,3],[-1,0,4]]


        while dq:
            i,j = dq.popleft()
            for p,q,sign in moves:
                a=i+p
                b=j+q
                if a<0 or a>=m or b<0 or b>=n:
                    continue
                if grid[i][j]==sign:
                    sign=0
                else: sign=1
                currcost=cost[i][j]+sign

                #we have a better path then skip
                if cost[a][b]!=-1 and cost[a][b]<=currcost:
                    continue
                
                #else 
                cost[a][b]=cost[i][j]+sign
                if sign ==0: 
                    dq.appendleft([a,b])
                else:
                    dq.append([a,b])
        
        return cost[m-1][n-1]
                



        