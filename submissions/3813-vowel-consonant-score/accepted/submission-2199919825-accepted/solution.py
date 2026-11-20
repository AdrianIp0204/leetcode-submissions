class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        vo = con = 0
        for c in s:
            if c in {'a','e','i','o','u'}:
                vo += 1
            elif c.isalpha():
                con += 1
        return 0 if con == 0 else vo//con
