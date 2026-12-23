# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def reverseList(self, head: ListNode | None) -> ListNode | None:
#         def solve(root,prev=None):
#             if root is None:
#                 return prev 

#             front = root.next
#             root.next = prev
#             prev = root
        
#             return solve(root.next)
#         return solve(head)
# ```python
class Solution:
    def reverseList(self, head):
        def solve(root, prev=None):
            if root is None:
                return prev

            front = root.next
            root.next = prev
            prev = root

            return solve(front, prev)

        return solve(head)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna