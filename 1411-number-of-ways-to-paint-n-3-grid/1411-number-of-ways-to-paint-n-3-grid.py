class Solution:
    def numOfWays(self, n: int) -> int:
        MOD = 10**9 + 7

        a = 6  # ABA patterns
        b = 6  # ABC patterns

        for i in range(1, n):
            new_a = (3*a + 2*b) % MOD
            new_b = (2*a + 2*b) % MOD

            a = new_a
            b = new_b

        return (a+b) % MOD