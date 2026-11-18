from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        if root.val == x or root.val == y:
            return False
        q = deque([root])
        while q:
            seen_x = False
            seen_y = False
            for _ in range(len(q)):
                node = q.popleft()
                if node.left and node.right:
                    if {node.left.val, node.right.val} == {x, y}:
                        return False

                if node.val == x:
                    if seen_y:
                        return True
                    seen_x = True
                elif node.val == y:
                    if seen_x:
                        return True
                    seen_y = True
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if seen_x or seen_y:
                return False
        return False
