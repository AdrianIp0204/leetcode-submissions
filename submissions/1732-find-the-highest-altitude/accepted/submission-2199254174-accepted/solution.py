class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        return max(max(accumulate(gain)), 0)
