class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        currStart, currEnd = newInterval[0], newInterval[1]

        res = []

        # iterate through all existing intervals
        for intStart, intEnd in intervals:

            # 1. current interval is completely before newInterval
            if intEnd < currStart:
                res.append([intStart, intEnd])

            # 2. current interval is completely after newInterval
            elif intStart > currEnd:
                res.append([currStart, currEnd])
                currStart, currEnd = intStart, intEnd

            # 3. current interval overlaps newInterval, so merge
            else:
                currStart = min(currStart, intStart)
                currEnd = max(currEnd, intEnd)

        # append the final (potentially merged) interval
        res.append([currStart, currEnd])

        return res