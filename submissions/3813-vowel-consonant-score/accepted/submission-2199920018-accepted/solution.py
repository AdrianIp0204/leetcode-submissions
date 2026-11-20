class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        vo = con = 0
        vowels = {'a','e','i','o','u'}
        for c in s:
            if c in vowels:
                vo += 1
            elif c.isalpha():
                con += 1
        return 0 if con == 0 else vo//con
