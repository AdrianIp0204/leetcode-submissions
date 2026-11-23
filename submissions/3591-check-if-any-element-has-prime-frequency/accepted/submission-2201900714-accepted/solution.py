from collections import Counter
class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        nap = Counter(nums)
        MAX = max(nap.values())
        primes = {2}
        for n in range(3, MAX + 1, 2):
            for i in primes:
                if n % i == 0:
                    break
            else:
                primes.add(n)
        for n in nap.values():
            if n in primes:
                return True
        return False
