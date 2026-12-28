#886. Possible Bipartition


class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        
        x = [-1]*(n+1)
        G = [[] for _ in range(n+1)]
        for u, v in dislikes:
            G[u].append(v)
            G[v].append(u)

        for i in range(1,n+1):

            if x[i] == -1:
                q=deque()
                q.append(i)
                x[i]=0
                
                while q:
                    vertex =q.popleft()
                    
                    for adjvertex in G[vertex]:
                        if x[adjvertex] == -1:
                                x[adjvertex] = 1 - x[vertex]
                                q.append(adjvertex)

                        elif x[adjvertex] == x[vertex]:
                            return False
        
        return True