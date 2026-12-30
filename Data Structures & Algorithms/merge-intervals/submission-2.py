class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i : i[0])
        currStart, currEnd = intervals[0][0], intervals[0][1]
        res = []

        # iterate through all existing intervals, skipping first
        for intStart, intEnd in intervals[1:]:

            # 1. current interval is completely before tracked interval
            if intEnd < currStart:
                res.append([intStart, intEnd])

            # 2. current interval is completely after tracked interval
            elif intStart > currEnd:
                res.append([currStart, currEnd])
                currStart, currEnd = intStart, intEnd

            # 3. current interval overlaps tracked interval, so merge
            else:
                currStart = min(currStart, intStart)
                currEnd = max(currEnd, intEnd)

        res.append([currStart, currEnd])
        return res