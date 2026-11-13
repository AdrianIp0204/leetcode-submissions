class SnapshotArray:

    def __init__(self, length: int):
        self.nums = [0] * length
        self.data = {}
        self.k = -1

    def set(self, index: int, val: int) -> None:
        self.nums[index] = val

    def snap(self) -> int:
        self.k += 1
        self.data[self.k] = self.nums.copy()
        return self.k
        

    def get(self, index: int, snap_id: int) -> int:
        return self.data[snap_id][index]


# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)
