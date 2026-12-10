class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()

        ans = 0
        i = 0
        j = 0
        
        while i < len(g) and j < len(s):
            if s[j] >= g[i]:
                ans+=1
                i+=1
                j+=1
            else:
            
                j+=1
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna