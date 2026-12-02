class Solution:
    def numOfWays(self, n: int) -> int:
        def mcoloring(r,c):
            nonlocal count
            if c>=3 : # to go to next row
                r=r+1
                c=0
            if r == n:
                count = (count+1) % (10**9+7)
                return

            while True:
                nextvalue(r,c)
                if x[r][c]==0: #no valid solution
                    break
                # if r==n-1 and c==2: # soln found
                #     break
                mcoloring(r,c+1)
                x[r][c]=0


        def nextvalue(r,c):
            while True:
                x[r][c]=(x[r][c]+1)%4
                if x[r][c]==0:#no valid solution
                    break
                for a,b in moves:
                    i=r+a
                    j=c+b
                    if  i>=0 and i<n and j>=0 and j<3 and x[r][c]==x[i][j]:
                        break
                else: return
                
        moves=[[0,-1],[-1,0]]
        x=[[0]*3 for _ in range(n)]
        count=0
        mcoloring(0,0)
        return count      