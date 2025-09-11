
import random


class Solution:
    def __init__(self, nums):
        self.hsh = {}
        for i, val in enumerate(nums):
            self.hsh.setdefault(val, []).append(i)

    def pick(self, target):
        return random.choice(self.hsh[target])


obj = Solution([1, 2, 3, 3, 3])
print(obj.pick(3))
print(obj.pick(1))
print(obj.pick(3))
