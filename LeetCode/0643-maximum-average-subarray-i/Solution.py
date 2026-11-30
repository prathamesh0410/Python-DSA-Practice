class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
        curr_window = sum(nums[:k])
        avg_window = curr_window

        for i in range(k,len(nums)):
            curr_window = curr_window - nums[i-k] + nums[i]
            avg_window = max(curr_window,avg_window)

        return avg_window/k   