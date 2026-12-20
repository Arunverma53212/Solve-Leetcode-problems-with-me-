class Solution:
    def climbStairs(self, n: int) -> int:
        # dp = [-1]*(n+1)
        # def solve(ind,dp):
        #     if ind==1 or ind==0:
        #         return 1
        #     if dp[ind] != -1:
        #         return dp[ind]
        #     dp[ind] =  solve(ind-1,dp) + solve(ind-2,dp)
        #     return dp[ind]
        # return solve(n,dp)
        # dp[0] = 1
        # dp[1] = 1
        # for num in range(2,n+1):
        #     dp[num] = dp[num-1]+ dp[num-2]
        # return dp[n]
    
        prev2 = 1
        prev1 = 1

        for i in range(2, n+1):
            curr = prev1 + prev2
            prev2 = prev1
            prev1 = curr

        return prev1


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna