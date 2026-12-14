class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = {}
        for i in strs:
            value = i 
            sw = sorted(i)
            
            sw = "".join(sw)
            if sw not in a:
                a[sw] = []
            
            a[sw].append(i)

        return list(a.values())

