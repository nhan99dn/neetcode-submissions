class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        base = intervals[0]
        for i in range(1, len(intervals)):
            # if not overlap, add base to res, and update base to be the current working interval
            cur = intervals[i]
            if base[1] < cur[0]:
                res.append(base)
                base = cur
                continue
            # if overlap, update base
            base = [min(base[0], cur[0]), max(base[1], cur[1])]
        res.append(base)
        return res
            
