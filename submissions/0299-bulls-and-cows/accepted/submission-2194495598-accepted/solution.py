from collections import Counter
class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        x = y = 0
        s, g = Counter(secret), Counter(guess)
        for i, j in zip(secret, guess):
            if i == j:
                x += 1
                s[i] -= 1
                g[j] -= 1
        for k, v in s.items():
            y += min(v, g.get(k, 0))
        return f'{x}A{y}B'
