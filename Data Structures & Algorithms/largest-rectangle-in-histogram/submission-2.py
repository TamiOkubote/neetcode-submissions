class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for i, height in enumerate(heights):
            #Determine the starting index for this bar
            start = i
            #While the current height is smaller than the height at the top of the stack:
            while stack and height < stack[-1][1]:
                #Pop the taller rectangle
                starting_index, popped_height = stack.pop()
                #Calculate its area
                width = i - starting_index
                area = width * popped_height
                start = starting_index

                #Update max_area
                max_area = max(max_area,area)

            #Push the current height and starting index
            stack.append((start, height))

        #Calculate areas of rectangles remaining in the stack
        for starting_index, remaining_height in stack:
            # Calculate the rectangle area
            width = len(heights) - starting_index
            area  = width * remaining_height

            #Update max_area
            max_area = max(max_area,area)

        return max_area