from math import inf
class Solution:
    def getDistance(self,points,k,l):
        return abs(points[k][0]-points[l][0])+abs(points[k][1]-points[l][1])

    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n=len(points)
        if n==1:
            return 0
        #find min in start edge
        k=0
        mincost=inf
        l=1
        near=[-1]
        dist=[0]
        for i in range(1,n):
            newdist= self.getDistance(points,k,i)
            near.append(k)
            dist.append(newdist)
            if newdist<mincost:
                l=i
                mincost=newdist
        
        near[l]=-1
        connected=[k,l]
        # for x in range(1,n):
        #     if near[x]!=-1 and dist[x]>self.getDistance(points,x,l):
        #         near[x]=l
        #         dist[x]=self.getDistance(points,x,l)
        j=l
        for i in range(1,n-1):
            #update near
            for x in range(1,n):
                if near[x]!=-1 and dist[x]>self.getDistance(points,x,j):
                    near[x]=j
                    dist[x]=self.getDistance(points,x,j)
            #get next closest node
            min=inf
            for x in range(1,n):
                if near[x]!=-1 and dist[x] <min :
                    min = dist[x]
                    j=x
            mincost+=min
            connected.append(j)
            near[j]=-1

        return mincost

        
        