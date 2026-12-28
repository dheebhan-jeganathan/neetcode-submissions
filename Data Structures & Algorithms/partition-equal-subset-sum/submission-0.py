class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        # if the total sum of nums is odd, then no
        # partitions can be made with even splits,
        # so automatically return False
        if sum(nums) % 2:
            return False

        # the "target sum" for a partition we are looking
        # for is half the total sum of nums, because
        # each group will contribute to half the total sum
        target = sum(nums) // 2
        # our dp list is false for all indices plus one
        # which represents our final case [target]
        # the first value is initialized to True as our base
        # case, since you can always sum to 0
        # just by including nothing
        dp = [False] * (target + 1)
        dp[0] = True

        # iterate over all num in input
        for num in nums:
            # iterate in reverse to see if any new entries
            # can be made with each num in our list
            for j in range(target, num - 1, -1):
                dp[j] = dp[j] or dp[j - num]

        # by the end, all the information has been forwarded
        # into dp[target], and if its True, then a partition
        # can be made, and if its False, it can't be
        return dp[target]