class Solution(object):
    def coinChange(self, coins, amount):
		    # we will store a "cache" for the min # coins required for all
		    # totals up to and including "amount"
		    # we give them an initial value of (amount + 1) as a
		    # filler value for those amounts that can't be reached,
		    # since no valid coin count will ever be greater than
		    # the total itself (worst case all 1's is still equal)
        dp = [amount + 1] * (amount + 1)
        # base case: the # of coins required for a total of 0 is 0
        dp[0] = 0

				# we now fill in our cache for all values [1, amount]
        for a in range(1, amount + 1):
		        # for each total, we need to check if its possible to add each
		        # coin in our currency
            for c in coins:
		            # if subtracting the current coin value keeps us
		            # in a nonnegative value, the coin can be added
                if a - c >= 0:
		                # we potentially update the current total
		                # with 1 + our cache value for a - c
                    dp[a] = min(dp[a], 1 + dp[a - c])

				# at the end, if dp[amount] got updated, it would
				# not be amount + 1, so we can return its value
				# if it still is amount + 1, then we know that
				# it was not a possible total given our currency,
				# so we can safely return -1
        return dp[amount] if dp[amount] != amount + 1 else -1