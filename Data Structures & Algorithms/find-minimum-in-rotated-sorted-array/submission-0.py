class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            midpoint = left + (right - left) // 2
            # Compare nums[midpoint] with nums[right]
            if nums[midpoint] > nums[right]:
                #right halve contains minimum, else the left halve has the minimum
                left = midpoint + 1
            else: 
                right = midpoint

        # Return the minimum value
        return nums[left]

        