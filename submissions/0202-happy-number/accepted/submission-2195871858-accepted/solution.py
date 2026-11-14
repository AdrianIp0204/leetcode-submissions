class Solution:
    def isHappy(self, n: int) -> bool:
        n = str(n)
        seen = {n}
        while True:
            curr = 0
            for c in n:
                curr += int(c) * int(c)
            if curr == 1:
                return True
            n = str(curr)
            if n in seen:
                return False
            seen.add(n)
