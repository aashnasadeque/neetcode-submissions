# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        '''
        input: head of a list, int n
        output: list w/ the head of the nth node removed

        head = [1,2,3,4], n = 2
               [1,2,4]

        '''

        dummy = ListNode(0, head)
        l, r = dummy, head
        # n = 2
        while n > 0:
            r = r.next
            n -= 1

        while r:
            r = r.next
            l = l.next
                
        l.next = l.next.next
        return dummy.next
            



        