class Bitset:

    def __init__(self, size: int):
        self.bit = [0] * size
        self.size = size
        self.ones = 0

    def fix(self, idx: int) -> None:
        if not self.bit[idx]:
            self.bit[idx] = 1
            self.ones += 1
        
    def unfix(self, idx: int) -> None:
        if self.bit[idx]:
            self.bit[idx] = 0
            self.ones -= 1

    def flip(self) -> None:
        self.bit = [bit^1 for bit in self.bit]
        self.ones = self.size - self.ones
        
    def all(self) -> bool:
        return self.ones == self.size

    def one(self) -> bool:
        return self.ones > 0

    def count(self) -> int:
        return self.ones

    def toString(self) -> str:
        return ''.join(map(str, self.bit))
        


# Your Bitset object will be instantiated and called as such:
# obj = Bitset(size)
# obj.fix(idx)
# obj.unfix(idx)
# obj.flip()
# param_4 = obj.all()
# param_5 = obj.one()
# param_6 = obj.count()
# param_7 = obj.toString()
