class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        wap = Counter(arr)
        curr = 0
        for c, v in wap.items():
            if v == 1:
                curr += 1
                if curr == k:
                    return c
        return ''
