class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque(
            [
                (i,j) for i in range(len(grid)) for j in range(len(grid[0])) if grid[i][j] == 2
            ]
        )
        visited = set([(i,j) for i, j in q])
        bananaCount = 0
        for row in grid:
            for _, val in enumerate(row):
                if val != 0:
                    bananaCount += 1 
        time = 0
        M, N = len(grid), len(grid[0])
        def addQ(i,j):
            if i < 0 or i >= M or j < 0 or j >= N or grid[i][j] != 1 or (i,j) in visited:
                return
            visited.add((i,j))
            q.append((i,j))
        while q:
            for i in range(len(q)):
                curI, curJ = q.popleft()
                addQ(curI + 1, curJ)
                addQ(curI - 1, curJ)
                addQ(curI, curJ + 1)
                addQ(curI, curJ - 1)
            if q:
                time += 1
        return time if len(visited) == bananaCount else -1


        