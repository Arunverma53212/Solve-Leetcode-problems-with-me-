class Solution:
    def nthFibonacci(self, n: int) -> int:
        # code here
        dp = [-1]*(n+1)
        def solve(n,dp):
            if n==0:
                return 0
            if n == 1:
                return 1
            if dp[n] != -1:
                return dp[n]
            dp[n] =  solve(n-1,dp) + solve(n-2,dp)
            return dp[n]
        return solve(n,dp)
        
            


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna