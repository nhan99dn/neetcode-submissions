class Solution:
    def merge(self, interval1: List[List[int]], interval2: List[List[int]]) -> List[List[int]]:
        return [min(interval1[0], interval2[0]), max(interval1[1], interval2[1])]
    
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i, res = 0, []
        # add all the intervals that end strictly before start of newInterval
        while i < len(intervals):
            if intervals[i][1] < newInterval[0]:
                res.append(intervals[i])
                i+=1
                continue
            break
            

        # merge all the interval overlap with newInterval
        while i < len(intervals):
            if newInterval[1] < intervals[i][0]:
                break
            newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
            i += 1
        
        res.append(newInterval)
        res.extend(intervals[i:])
        return res
            
            
        