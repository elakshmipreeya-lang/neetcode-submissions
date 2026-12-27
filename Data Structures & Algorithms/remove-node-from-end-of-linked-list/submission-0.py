# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy=ListNode()
        dummy.next=head
        current=head
        prev=dummy
        for i in range(0,n):
            current=current.next
        while current!=None:
            prev=prev.next
            current=current.next
        prev.next=prev.next.next
        return dummy.next