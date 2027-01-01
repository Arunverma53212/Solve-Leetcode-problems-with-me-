class Solution:
    def minCostClimbingStairs(self, cost):
        n = len(cost)
        """recursion"""
        # def solve(i):
        #     if i >= n:
        #         return 0

        #     one = cost[i] + solve(i + 1)
        #     two = cost[i] + solve(i + 2)

        #     return min(one, two)

        # return min(solve(0), solve(1))
        
        # dp = [-1] * (n+1)
        # def solve(ind,dp):
        #     if ind >= n:
        #         return 0
        #     if dp[ind] != -1:
        #         return dp[ind]
        #     one = cost[ind] + solve(ind+1,dp)
        #     two = cost[ind] + solve(ind+2,dp)
 
        #     dp[ind] = min(one,two)
        #     return dp[ind]
        # return  min(solve(0, dp), solve(1, dp))
        dp = [0] * (n+1)
        for i in range(2,n+1):
            one = dp[i-1] + cost[i-1] 
            two = dp[i-2] + cost[i-2] 

            dp[i] = min(one,two)
        return dp[n]
 
 



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna