class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            midpoint = left + (right - left) // 2

            # Check whether nums[midpoint] equals target
            if nums[midpoint] == target:
                return midpoint
            # Determine whether the left half is sorted
            if nums[left] <= nums[midpoint]:
                # If target lies inside the sorted left half:
                if nums[left] <= target < nums[midpoint]:
                    # Move right boundary
                    right = midpoint - 1
                # Otherwise:
                else:
                    # Move left boundary
                    left = midpoint + 1

            # Otherwise, the right half is sorted
            # If target lies inside the sorted right half:
            elif nums[midpoint] < target <= nums[right]:
                # Move left boundary
                left = midpoint + 1
            # Otherwise:
            else:
                # Move right boundary
                right = midpoint - 1
        return -1
