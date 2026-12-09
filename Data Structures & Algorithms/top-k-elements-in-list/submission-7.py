from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        s = []
        print(freq.values())
        for i in freq.values():
            if i >= k:
                s.append(i)
        return s