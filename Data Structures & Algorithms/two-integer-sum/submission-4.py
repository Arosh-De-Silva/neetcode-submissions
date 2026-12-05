class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # Value --> Index
        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in seen:
                return [seen[compliment], i]
            else:
                seen[nums[i]] = i






















        '''
        seen = {}
        for i in range(len(nums)):
            if target - nums[i] in seen:
                return [seen[target - nums[i]], i]
            else:
                seen[nums[i]] = i
        '''