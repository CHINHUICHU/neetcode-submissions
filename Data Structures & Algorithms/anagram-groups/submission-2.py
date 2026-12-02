class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        table = defaultdict(list)
        for s in strs:
            count = defaultdict(int)
            for char in s:
                count[char] += 1
            table[frozenset(count.items())].append(s)
        
        return list(table.values())
        
