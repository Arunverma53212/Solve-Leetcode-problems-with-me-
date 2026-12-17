import heapq

class Solution:
    def findKthLargest(self, nums, k):
        ans = []

        n = len(nums)

        for i in range(k):
            heapq.heappush(ans, nums[i])

        for i in range(k, n):
            if nums[i] > ans[0]:
                heapq.heappushpop(ans, nums[i])

        return ans[0]

            


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna