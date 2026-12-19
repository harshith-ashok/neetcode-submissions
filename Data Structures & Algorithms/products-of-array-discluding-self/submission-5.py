from itertools import accumulate
from operator import mul

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pref = list(accumulate(nums, mul, initial=1))
        suf = list(accumulate(reversed(nums), mul, initial=1))
        return [pref[i] * suf[n-i-1] for i in range(n)]