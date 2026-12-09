class Solution:

    def encode(self, strs: List[str]) -> str:
        return "_".join(strs)

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return [""]
        elif s == [""]:
            return []
        else:
            return list(s.split("_"))