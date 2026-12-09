from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        s = []
        for i,j in freq.items():
            if i >= k:
                s.append(i)
        return s