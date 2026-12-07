class Solution:
    def kthSmallest(self, root, k):
        count = [0]
        res = [None]

        def inorder(node):
            if not node or res[0] is not None:
                return

            inorder(node.left)

            count[0] += 1

            if count[0] == k:
                res[0] = node.val
                return

            inorder(node.right)

        inorder(root)
        return res[0]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna