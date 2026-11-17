class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        return sum(map(lambda n: int(max(str(n))*len(str(n))), nums))
