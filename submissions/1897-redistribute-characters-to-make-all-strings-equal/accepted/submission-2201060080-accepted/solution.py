class Solution:
    def makeEqual(self, words: list[str]) -> bool:
        n = len(words)
        wap = Counter(''.join(words))
        for v in wap.values():
            if v % n != 0:
                return False
        return True
