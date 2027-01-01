
class Solution:
    def numSubmatrixSumTarget(self, matrix: list[list[int]], target: int) -> int:

        m = len(matrix)
        n = len(matrix[0])

        answer = 0

        for top in range(m):

            compressed = [0] * n

            for bottom in range(top, m):

                # Compress the selected rows into 1D
                for col in range(n):
                    compressed[col] += matrix[bottom][col]

                # Count subarrays with sum = target
                freq = {0: 1}
                prefix = 0
                count = 0

                for num in compressed:

                    prefix += num

                    needed = prefix - target

                    if needed in freq:
                        count += freq[needed]

                    freq[prefix] = freq.get(prefix, 0) + 1

                answer += count

        return answer
