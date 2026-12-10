class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res={}
        for s in strs:
            r="".join(sorted(s))
            if r not in res:
                res[r]=[s]
            else:
                res[r].append(s)
        return list(res.values())
