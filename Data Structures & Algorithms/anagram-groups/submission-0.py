class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        table = defaultdict(list)

        for s in strs:
            key = tuple(sorted(s))
            table[key].append(s)
        
        # print(table.values())
        
        return list(table.values())
        