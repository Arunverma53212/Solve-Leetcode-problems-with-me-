class Solution:
    def minCostClimbingStairs(self, cost):
        n = len(cost)

        prev2 = 0
        prev = 0

        for i in range(2, n + 1):
            one = prev + cost[i-1]
            two = prev2 + cost[i-2]

            curr = min(one, two)

            prev2 = prev
            prev = curr

        return prev

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna