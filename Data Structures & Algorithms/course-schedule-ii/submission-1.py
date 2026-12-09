from collections import defaultdict
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        deps = defaultdict(list)
        # keep track course -> course to take next
        for crs, pre in prerequisites:
            deps[crs].append(pre)

        visit, cycle, res = set(), set(), []
        # return if cycle detected
        def dfs(crs) -> bool:
            if crs in visit:
                return False
            if crs in cycle:
                return True
            
            cycle.add(crs)
            for pre in deps[crs]:
                if dfs(pre) == True:
                    return True
            visit.add(crs)
            cycle.remove(crs)
            res.append(crs)
            return False
        
        for crs in range(numCourses):
            if dfs(crs) == True:
                return []
        return res