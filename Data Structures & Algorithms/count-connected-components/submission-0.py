class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        eMap = {i: [] for i in range(n)}
        for ori, dst in edges:
            eMap[ori].append(dst)
            eMap[dst].append(ori)
        
        visited = set()
        def dfs(cur):
            if cur in visited:
                return
            visited.add(cur)
            for nei in eMap[cur]:
                if nei != cur:
                    dfs(nei)
        count = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
        
        return count
