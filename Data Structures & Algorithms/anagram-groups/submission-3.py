class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for word in strs:
            so = "".join(sorted(word))
            if so in seen:
                seen[so].append(word)
            else:
                seen[so] = [word]
        return list(seen.values())
