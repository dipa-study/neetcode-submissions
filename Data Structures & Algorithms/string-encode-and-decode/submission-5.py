class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += f"{len(s)}@{s}"
        return res
  
    def decode(self, s: str) -> List[str]:
        print(len(s))
        res, i = [] , 0

        while i < len(s):
            j = i
            while s[j] != "@":
                j += 1
            length = int(s[i : j])
            new_str = s[j + 1 : j + 1 + length]
            res.append(new_str)
            i = j + 1 + length
              
        return res


