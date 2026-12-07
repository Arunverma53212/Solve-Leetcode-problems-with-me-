class Solution:
    def kthSmallest(self, root, k):
        self.count = 0
        self.res = None

        def inorder(node):
            if not node or self.res:
                return
            inorder(node.left)
            self.count += 1
            if self.count == k:
                self.res = node
                return
            inorder(node.right)

        inorder(root)
        return self.res.val

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna