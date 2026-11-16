class BusBooking:

    def __init__(self, n: int):
        self.data = {}
        self.total = 0

    def toggle(self, seat: str) -> None:
        if seat in self.data:
            self.total -= self.data.pop(seat)
        else:
            middle = {"A": "B", "D": "C"}.get(seat[0], "") + seat[1:]
            self.data[seat] = 3 if middle in self.data else 1
            self.total += self.data[seat]

    def getTotalTime(self) -> int:
        return self.total
        

    def getMinTime(self) -> int:
        return len(self.data)


# Your BusBooking object will be instantiated and called as such:
# obj = BusBooking(n)
# obj.toggle(seat)
# param_2 = obj.getTotalTime()
# param_3 = obj.getMinTime()
