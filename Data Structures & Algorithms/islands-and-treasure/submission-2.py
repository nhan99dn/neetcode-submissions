class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        M,N=len(grid), len(grid[0])
        # bfs rest of the land reachable and record steps
        def bfs(i,j):
            nonlocal M, N
            q = deque([(i, j, 0)])
            seen = set()
            while q:
                i, j, step = q.popleft()
                if i < 0 or i >= M or j < 0 or j >= N or grid[i][j] == -1 or (i, j) in seen:
                    continue
                # skip this since there's already closer treasure
                if grid[i][j] < step:
                    continue
                grid[i][j] = min(grid[i][j], step)
                seen.add((i,j))
                q.append((i + 1, j, step + 1))
                q.append((i - 1, j, step + 1))
                q.append((i, j + 1, step + 1))
                q.append((i, j - 1, step + 1))
        
        for i in range(M):
            for j in range(N):
                if grid[i][j] == 0:
                    bfs(i,j)

