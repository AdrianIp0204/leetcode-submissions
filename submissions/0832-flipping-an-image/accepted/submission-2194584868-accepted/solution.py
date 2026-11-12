class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        res = []
        for row in image:
            tmp = []
            for n in reversed(row):
                tmp.append(int(n!=1))
            res.append(tmp)
        return res
