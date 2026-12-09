"""
model prereqs to be directed graph, where we keep the map of all the prereqs for given course.

Then we do dfs through the graph, if there's at any point cycle (visit a seen node), then we have a cycle in our dependency graph, which means the deps can not be solved

"""
from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereqs = defaultdict(list)
        for f, t in prerequisites:
            prereqs[f].append(t)
        
        visiting = set()
        def dfs(cur):
            if cur in visiting:
                return False
            if prereqs[cur] == []:
                return True

            visiting.add(cur)
            for p in prereqs[cur]:
                if not dfs(p):
                    return False
            visiting.remove(cur)
            prereqs[cur] = []
            return True

        for n in range(numCourses):
            if not dfs(n):
                return False
        return True
            

