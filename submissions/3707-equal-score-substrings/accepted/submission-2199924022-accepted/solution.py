class Solution:
    def scoreBalance(self, s: str) -> bool:
        s = [ord(c)-96 for c in s]
        left, right = 0, sum(s)
        for c in s:
            left += c
            right -= c
            if left == right:
                return True
        return False
