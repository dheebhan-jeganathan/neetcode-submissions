class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # variables to keep track of current "interval" we're tracking
        # res list that gets appended as each interval gets processed
        intervals.sort(key = lambda i : i[0])
        currStart, currEnd = intervals[0][0], intervals[0][1]
        res = []
        check = False

        # iterate through all existing intervals
        for intStart, intEnd in intervals:
            if not check:
                check = True
                continue

            # 1. current interval is completely before newInterval
            if intEnd < currStart:
		            # simply process the new interval, no need to update
		            # currStart and currEnd
                res.append([intStart, intEnd])

            # 2. current interval is completely after newInterval
            elif intStart > currEnd:
		            # process current interval, and now make the new interval
		            # the interval we are tracking (a.k.a. current interval)
                res.append([currStart, currEnd])
                currStart, currEnd = intStart, intEnd

            # 3. current interval overlaps newInterval, so merge
            else:
		            # choose bounds that encompass our two intervals as
		            # the current interval we're tracking
                currStart = min(currStart, intStart)
                currEnd = max(currEnd, intEnd)

        # append the final interval, which may be a fully merged one, 
        # and safely return filled res list
        res.append([currStart, currEnd])
        return res