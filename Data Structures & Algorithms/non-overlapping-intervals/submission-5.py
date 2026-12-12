class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0
        intervals.sort()
        prevEnd = intervals[0][1]
        for i in range(1, len(intervals)):
            cur = intervals[i]
            # not overlap, move on
            if prevEnd <= cur[0]:
                prevEnd = cur[1]
                continue
            # compare the end interval, and greedy choose the lower one
            count += 1
            # change the base if cur range is strictly less than
            prevEnd = min(prevEnd, cur[1])
        return count                