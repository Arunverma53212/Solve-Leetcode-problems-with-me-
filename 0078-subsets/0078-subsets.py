class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        def solve(result,nums,index,subset):
            if index == len(nums):
                result.append(subset.copy())
                return
            subset.append(nums[index])
            solve(result,nums,index+1,subset)
            subset.pop()
            solve(result,nums,index+1,subset)
        solve(result,nums,0,[])
        return result


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna