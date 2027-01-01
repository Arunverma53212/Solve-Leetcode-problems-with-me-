class Solution:
    def minCost(self, height: list[int]) -> int:
        # code here
        # dp = [-1]*len(height)
        # def solve(ind,dp):
        #     if ind == 0:
        #         return 0
                
        #     if dp[ind] != -1:
        #         return dp[ind]
                
        #     diff1 = solve(ind-1,dp) + abs(height[ind] - height[ind-1])
        #     if ind > 1:
        #         diff2 = solve(ind-2,dp) + abs(height[ind] - height[ind-2])
        #     else:
        #         diff2 = float("inf")
        #     dp[ind] =  min(diff1,diff2)
        #     return dp[ind]
        # return solve(len(height)-1,dp)
        
        # dp[0] = 0
        # for num in range(1,len(height)):
        #     diff1 = dp[num-1] + abs(height[num] - height[num-1])
        #     if num > 1:
        #         diff2 = dp[num-2] + abs(height[num] - height[num-2])
        #     else:
        #         diff2 = float("inf")
        #     dp[num] =min(diff1,diff2)
        # return dp[len(height)-1]
             
        prev1 = 0
        prev2 = 0
        for i in range(1,len(height)):
            diff1 = prev1 + abs(height[i]-height[i-1])
            
            if i > 1:
                diff2 = prev2 +  abs(height[i]-height[i-2])
            else:
                diff2 = float("inf")
            curr = min(diff1,diff2)
            prev2 = prev1
            prev1 = curr
        return prev1
            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna