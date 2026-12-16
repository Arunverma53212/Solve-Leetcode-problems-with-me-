class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = ""
        for i in range(0,len(strs[0])):
            char = strs[0][i]
            for j in strs:
                if i>=len(j) or char!=j[i] :
                    return ans
            ans+=char
        return ans
            

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna