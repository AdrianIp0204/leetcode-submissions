# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        tmp = []
        while head:
            tmp.append(head.val)
            head = head.next
        tmp.sort()
        res = ListNode()
        tail = res
        for n in tmp:
            tail.next = ListNode(n)
            tail = tail.next
        return res.next
