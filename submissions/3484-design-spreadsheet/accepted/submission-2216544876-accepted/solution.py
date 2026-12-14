class Spreadsheet:

    def __init__(self, rows: int):
        self.sheet = {chr(a):[0]*rows for a in range(65, 91)}

    def setCell(self, cell: str, value: int) -> None:
        col, row = cell[0], int(cell[1:]) - 1
        self.sheet[col][row] = value

    def resetCell(self, cell: str) -> None:
        col, row = cell[0], int(cell[1:]) - 1
        self.sheet[col][row] = 0
        

    def getValue(self, formula: str) -> int:
        a, b = formula.lstrip('=').split('+')
        res = 0
        if a[0].isalpha():
            res += self.sheet[a[0]][int(a[1:]) - 1]
        else:
            res += int(a)
        if b[0].isalpha():
            res += self.sheet[b[0]][int(b[1:]) - 1]
        else:
            res += int(b)
        return res

# Your Spreadsheet object will be instantiated and called as such:
# obj = Spreadsheet(rows)
# obj.setCell(cell,value)
# obj.resetCell(cell)
# param_3 = obj.getValue(formula)
