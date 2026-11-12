# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        nap = set()
        tail = root
        tmp = [tail]
        while tmp:
            node = tmp.pop()
            if k - node.val in nap:
                return True
            if node.left:
                tmp.append(node.left)
            if node.right:
                tmp.append(node.right)
            nap.add(node.val)
        return False
