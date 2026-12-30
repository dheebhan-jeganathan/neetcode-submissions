class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0

        # sort by ending time
        intervals.sort(key = lambda i : i[1])

        currEnd = intervals[0][1]
        res = 0

        # iterate through all existing intervals, skipping first
        for intStart, intEnd in intervals[1:]:

            # 1. current interval doesn't overlap tracked interval
            if intStart >= currEnd:
                currEnd = intEnd

            # 2. current interval overlaps tracked interval
            else:
                res += 1

        return res