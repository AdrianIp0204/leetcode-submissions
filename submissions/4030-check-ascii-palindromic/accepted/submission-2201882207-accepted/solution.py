class Solution:
    def isPalindromic(self, s: str) -> bool:
        tmp = []
        for c in s:
            tmp.append(f'{ord(c):08b}')
        bs = ''.join(tmp)
        l, r = 0, len(bs) - 1
        while l < r:
            if bs[l] != bs[r]:
                return False
            l += 1
            r -= 1
        return True
