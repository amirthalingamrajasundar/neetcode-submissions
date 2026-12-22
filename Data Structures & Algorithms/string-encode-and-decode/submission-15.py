class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for val in strs:
            res += str(len(val)) + "#" + val
        return res

    def decode(self, s: str) -> List[str]:
        if not len(s):
            return []
        res = []
        while len(s):
            lc = ""
            i = 0
            for c in s:
                i += 1
                if c == "#":
                    break
                lc += c
            lc = int(lc)
            res.append(s[i : i + lc])
            s = s[i + lc : ]
        return res