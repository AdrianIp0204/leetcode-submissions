"""
# Definition for Employee.
class Employee:
    def __init__(self, id: int, importance: int, subordinates: List[int]):
        self.id = id
        self.importance = importance
        self.subordinates = subordinates
"""

class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:
        def search(e):
            tmp = nap[e].importance
            for s in nap[e].subordinates:
                tmp += search(s)
            return tmp
        nap = {e.id: e for e in employees}
        return search(id)
