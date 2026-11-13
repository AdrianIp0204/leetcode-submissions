class SnapshotArray:

    def __init__(self, length: int):
        self.nums = [[[-1,0]] for _ in range(length)]
        self.k = 0

    def set(self, index: int, val: int) -> None:
        arr = self.nums[index]
        if arr[-1][0] == self.k:
            arr[-1][1] = val
        else:
            arr.append([self.k, val])

    def snap(self) -> int:
        self.k += 1
        return self.k - 1
        

    def get(self, index: int, snap_id: int) -> int:
        arr = self.nums[index]
        l, r = 0, len(arr) - 1
        while l <= r:
            mid = (l+r) // 2
            if arr[mid][0] == snap_id:
                return arr[mid][1]
            if arr[mid][0] > snap_id:
                r = mid - 1
            else:
                l = mid + 1
        return 0



# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)
