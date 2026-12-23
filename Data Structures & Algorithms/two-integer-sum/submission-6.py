class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        track = {} # {num: i}
        for i, num in enumerate(nums):
            num_to_check = target - num
            if num_to_check in track:
                return [track[num_to_check], i]
            track[num] = i
        