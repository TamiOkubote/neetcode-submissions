class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #initialse 2 pointers, one on the left, one on the right
        leftPointer = 0
        rightPointer = len(heights) - 1
        max_area = 0
        #while loop to iterate through list, with left Pointr < right Pointer
        while leftPointer < rightPointer:
            width = rightPointer - leftPointer
            height = min(heights[leftPointer], heights[rightPointer])
        #calculation for amount of water
            area = width * height
            max_area = max(area, max_area)
            if heights[leftPointer] < heights[rightPointer]:
                leftPointer += 1
            elif heights[rightPointer] < heights[leftPointer]:
                rightPointer -= 1
            elif heights[rightPointer] == heights[leftPointer]:
                leftPointer += 1
        #return maximum amount of water found
        return max_area
        