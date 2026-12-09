class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        seen = set()
        M, N = len(grid), len(grid[0])
        def dfs(i,j):
            if (i,j) in seen:
                return
            if i < 0 or i >= M or j < 0 or j >= N:
                return
            seen.add((i, j))
            if grid[i][j] == "0":
                return
            # on island, keep explore 4 directions
            dfs(i+1,j)
            dfs(i,j+1)
            dfs(i-1,j)
            dfs(i,j-1)

        for i in range(M):
            for j, ch in enumerate(grid[i]):
                if (i, j) in seen or grid[i][j] == "0":
                    seen.add((i,j))
                    continue
                dfs(i, j)
                count+=1
        return count

        
