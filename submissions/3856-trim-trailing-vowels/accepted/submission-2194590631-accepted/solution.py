class Solution:
    def trimTrailingVowels(self, s: str) -> str:
        s = list(s)
        while s and s[-1] in {'a','e','i','o','u'}:
            s.pop()
        return ''.join(s)
