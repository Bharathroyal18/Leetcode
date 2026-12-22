# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head):
        left = head
        right = head

        while right and right.next:
            left = left.next
            right = right.next.next  # Phase 1: Detect cycle

            if left == right:    
                left = head   # Phase 2: reset left to 0[head]
                                #Find cycle starting node

                while left != right:
                    left = left.next
                    right = right.next

                return right #return left or right both equal

        return None