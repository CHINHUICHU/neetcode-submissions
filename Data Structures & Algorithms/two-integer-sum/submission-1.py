class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = defaultdict(int)
        for i in range(len(nums)):
            # print(nums[i], target - nums[i], target - nums[i] in d)
            if target - nums[i] in d:
                return [d[target - nums[i]], i]
            d[nums[i]] = i
                
        return [-1, -1]
        