"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nap = {None:None}

        curr = head
        while curr:
            nap[curr] = Node(curr.val)
            curr = curr.next

        curr = head

        while curr:
            nap[curr].next = nap[curr.next]
            nap[curr].random = nap[curr.random]
            curr = curr.next

        return nap[head]
