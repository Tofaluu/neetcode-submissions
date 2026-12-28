# overlapping if start of second interval before end of first interval
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        new_intervals = []
        current = [intervals[0][0], intervals[0][1]]
        for i in range(1, len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]
            if start <= current[1]:
                current[1] = max(current[1], end)
            else:
                new_intervals.append(current)
                current = [start, end]
        new_intervals.append(current)
        
        return new_intervals


