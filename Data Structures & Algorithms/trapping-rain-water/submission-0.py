class Solution:
    def trap(self, height: List[int]) -> int:
        #initialise pointers, with one on the left, and one on the right
        leftPointer = 0
        rightPointer = len(height) - 1
        leftMax = 0
        rightMax = 0
        #initialise area  to equal 0
        total_water = 0
        #while loop iterating through list while leftPointer < rightPointer
        while leftPointer < rightPointer:
            if height[leftPointer] <= height[rightPointer]:
                leftMax = max(leftMax, height[leftPointer])
                total_water += leftMax - height[leftPointer]
                leftPointer += 1
            else :
                rightMax = max(rightMax, height[rightPointer])
                total_water += rightMax - height[rightPointer]
                rightPointer -= 1
        return total_water
        