class Solution:
    def rob(self, nums: List[int]) -> int:
			  # edge case: if list is only 1 long, best option is to 
			  # rob that house, so simply return only list value
        if len(nums) == 1:
            return nums[0]

				# final answer is the maximum of the two cases
        return max(
		        # start at 1st, end at last
            self.helper(nums, 1, len(nums)),
            # start at 0th, end at second to last
            self.helper(nums, 0, len(nums) - 1)
        )

		# effectively same code as House Robber I, view those comments
    def helper(self, nums, left, right):
        rob1, rob2 = 0, 0

				# only change: left and right params for range instead of just right
        for i in range(left, right):
            temp = max(nums[i] + rob1, rob2)
            rob1 = rob2
            rob2 = temp

        return rob2