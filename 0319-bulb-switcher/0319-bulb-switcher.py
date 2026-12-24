class Solution:
    def bulbSwitch(self, n: int) -> int:

        if n==0: return n

        x=3
        upper_limit=3
        for i in range (1,n+1):
            if n<=upper_limit:
                return i
            else:
                x+=2
                upper_limit=upper_limit+x
        return n
