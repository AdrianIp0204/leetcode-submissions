class Solution:
    def countMonobit(self, n: int) -> int:
        return n.bit_length() + 1 if n.bit_length() == n.bit_count() else n.bit_length()
