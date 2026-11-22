class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> list[int]:
        res = set()
        @cache
        def search(xn, yn):
            curr = pow(x, xn) + pow(y, yn)
            if curr > bound:
                return
            res.add(curr)
            search(xn+1, yn)
            search(xn, yn+1)
        search(0, 0)
        return list(res)
