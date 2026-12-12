class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0
        intervals.sort()
        base = intervals[0]
        for i in range(1, len(intervals)):
            cur = intervals[i]
            # not overlap, move on
            if base[1] <= cur[0]:
                base = cur
                continue
            # compare the interval length, and greedy choose the shorter length
            count += 1
            # change the base if cur range is strictly less than
            if base[1] > cur[1]:
                base = cur
        return count                