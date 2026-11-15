class Solution:
    def maxDifference(self, nums: list[int]) -> int:
        nums.reverse()
        alice = bob = 0
        turn_alice = True
        while len(nums) > 2:
            if nums[-1] % 3 == 0:
                if nums[-2] % 3 == 0:
                    if turn_alice:
                        alice += nums.pop() + nums.pop()
                        turn_alice = False
                    else:
                        bob += nums.pop() + nums.pop()
                        turn_alice = True
                else:
                    if turn_alice:
                        alice += nums.pop() + nums.pop()
                    else:
                        bob += nums.pop() + nums.pop()
            else:
                if nums[-2] % 3 == 0:
                    if turn_alice:
                        alice += nums.pop() + nums.pop()
                    else:
                        bob += nums.pop() + nums.pop()
                else:    
                    if turn_alice:
                        alice += nums.pop()
                    else:
                        bob += nums.pop()
        
        if nums:
            if turn_alice:
                alice += sum(nums)
            else:
                bob += sum(nums)

        return alice - bob
