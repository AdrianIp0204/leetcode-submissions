class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        return [[n^1 for n in reversed(row)]for row in image]
