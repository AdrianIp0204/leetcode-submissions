class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        return sum(arr) % k == 0
