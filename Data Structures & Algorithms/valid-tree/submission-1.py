"""
valid tree:
1. given node, all node undirected node is its children, and all other its children
2. there's will always be one root

Assuming all inputs are sanitize and corrected
Solve
1. go through list of edges and create adjList for given node
2. find the root, if can not find only one root (0 or more than 1) return False right away
3. add root to the queue(bfs) or stack(dfs)
4. do bfs or dfs and keep track of the visited node
5. if there's case where we visit not that already in the visited set, return False right away
"""

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > (n-1):
            return False
        
        hmap = {i:[] for i in range(n)}
        for ori, dst in edges:
            # undirected graph
            hmap[ori].append(dst)
            hmap[dst].append(ori)
        
        visited= set()
        # return valid
        def dfs(cur, par):
            if cur in visited:
                return False

            visited.add(cur)
            for nei in hmap[cur]:
                if nei != par:
                    if not dfs(nei, cur):
                        return False
            return True
        return dfs(0, -1) and len(visited) == n