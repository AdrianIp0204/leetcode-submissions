class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        return max(a,b,c) - min(a,b,c) - max(c-a-b, b-a-c, a-b-c, 0)
