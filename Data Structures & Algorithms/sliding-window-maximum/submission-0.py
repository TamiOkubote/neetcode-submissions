from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        leftPointer = 0
        rightPointer = 0
        dq = deque()
        results = []

        while rightPointer < len(nums):
            while dq and (dq[0] < leftPointer):
                dq.popleft()
            while dq and nums[dq[-1]] <= nums[rightPointer]:
                dq.pop()
            # Append the incoming index
            dq.append(rightPointer)
                # If a complete window has formed:
            if (rightPointer - leftPointer + 1) == k:
                # Append its maximum to results
                results.append(nums[dq[0]])
                # Advance the left pointer
                leftPointer += 1

            rightPointer += 1

        return results