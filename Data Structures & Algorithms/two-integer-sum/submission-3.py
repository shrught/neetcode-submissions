class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lookup = {}
        for i, n in enumerate(nums):
            lookup[n] = i

        for i, n in enumerate(nums):
            diff = target - n
            if diff in lookup and lookup[diff] != i:
                return [i, lookup[diff]]
        return []

        