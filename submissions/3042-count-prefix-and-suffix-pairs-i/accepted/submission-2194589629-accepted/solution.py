class Solution:
    def countPrefixSuffixPairs(self, words: List[str]) -> int:
        n = len(words)
        res = 0
        for i in range(n):
            l = len(words[i])
            for j in range(i+1,n):
                if l <= len(words[j]) and words[j].startswith(words[i]) and words[j].endswith(words[i]):
                    res += 1
        return res
