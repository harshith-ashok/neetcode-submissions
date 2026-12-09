class Solution:

    def encode(self, strs: List[str]) -> str:
        normalized = [""] + strs 
        return '\s'.join(normalized)

    def decode(self, s: str) -> List[str]:
        return s.split('\s')[1:]