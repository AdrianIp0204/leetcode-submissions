class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        n = len(grid)
        for i in range(n-2, -1, -1):
            for j in range(n):
                if j == 0:
                    grid[i][j] += grid[i+1][j+1] 
                elif j == n - 1:
                    grid[i][j] += grid[i+1][j-1] 
                else:
                    grid[i][j] += min(grid[i+1][j+1], grid[i+1][j-1])

        return min(grid[0])
