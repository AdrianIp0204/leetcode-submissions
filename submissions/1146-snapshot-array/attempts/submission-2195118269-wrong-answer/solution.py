class SnapshotArray:

    def __init__(self, length: int):
        self.nums = [{}] * length
        self.k = 0

    def set(self, index: int, val: int) -> None:
        self.nums[index][self.k] = val

    def snap(self) -> int:
        self.k += 1
        return self.k - 1
        

    def get(self, index: int, snap_id: int) -> int:
        return self.nums[index].get(snap_id, 0)


# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)
