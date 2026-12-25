class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        ans=[]
        m=len(matrix)
        n=len(matrix[0])

        top = 0
        bottom = m - 1
        left = 0
        right = n - 1
        while top <= bottom and left <= right:

            #right
            for j in range(left, right + 1):
                ans.append(matrix[top][j])
            top += 1

            #down
            for i in range(top, bottom + 1):
                ans.append(matrix[i][right])
            right -= 1
            
            # left
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    ans.append(matrix[bottom][j])
                bottom -= 1

            # up
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    ans.append(matrix[i][left])
                left += 1
        
        return ans


