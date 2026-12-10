# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''Algorithm:
            - Define a previous and current pointer
            - Previous points to None, Current points to the head
            - Current now points to previous
        '''

        prev, cur = None, head

        while cur != None:
            nxt = cur.next      # Before changing direction of arrow, save the way forward
            cur.next = prev     # Arrow of cur points to prev (backwards)
            prev = cur          # prev now holds the next node
            cur = nxt           # cur now holds the next node

        return prev