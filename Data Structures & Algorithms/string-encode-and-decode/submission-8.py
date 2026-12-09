class Solution:

    def encode(self, strs: List[str]) -> str:
        normalized = [""] + strs 
        return '%%'.join(normalized)

    def decode(self, s: str) -> List[str]:
        return s.split('%%')[1:]