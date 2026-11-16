from collections import deque
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        nums1 = nums2 = 0
        while l1 and l2:
            nums1 = nums1 * 10 + l1.val
            nums2 = nums2 * 10 + l2.val
            l1 = l1.next
            l2 = l2.next
        while l1:
            nums1 = nums1 * 10 + l1.val
            l1 = l1.next
        while l2:
            nums2 = nums2 * 10 + l2.val
            l2 = l2.next
        n = nums1 + nums2
        res = ListNode()
        tail = res
        for d in str(n):
            tail.next = ListNode(int(d))
            tail = tail.next
        return res.next
