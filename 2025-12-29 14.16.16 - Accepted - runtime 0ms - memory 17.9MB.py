class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        # Sum primary diagonal (i,i) and secondary diagonal (i, n-1-i)
        # If n is odd, center is counted twice, so subtract once
        # Time: O(n), Space: O(1)
        n = len(mat)
        total = 0
        for i in range(n):
            total += mat[i][i]  # Primary diagonal
            total += mat[i][n - 1 - i]  # Secondary diagonal
        # If n is odd, center was counted twice
        if n % 2 == 1:
            total -= mat[n // 2][n // 2]
        return total