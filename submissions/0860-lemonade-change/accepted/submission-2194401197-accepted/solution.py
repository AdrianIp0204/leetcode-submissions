class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        nap = defaultdict(int)
        for n in bills:
            if n == 5:
                nap[5] += 1
            elif n == 10:
                nap[5] -= 1
                if nap[5] < 0:
                    return False
                nap[10] += 1
            else:
                if nap[10] > 0:
                    nap[10] -= 1
                    nap[5] -= 1
                else:
                    nap[5] -= 3
                if nap[5] < 0:
                    return False
        return True
