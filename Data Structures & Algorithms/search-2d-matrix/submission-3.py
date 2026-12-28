class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Determine number of rows and columns
        rows = len(matrix)
        cols = len(matrix[0])
        # Initialise left and right pointers
        left = 0
        right = (rows * cols) - 1
        while left <= right:
            # Calculate midpoint
            midpoint =left + (right - left) // 2
            # Convert midpoint to row index
            row = midpoint // cols
            # Convert midpoint to column index
            col = midpoint % cols
            # Compare matrix element with target
            if matrix[row][col] == target:
            # If matching, return True
                return True
            # Otherwise, adjust left or right pointer
            if target > matrix[row][col]:
                left = midpoint + 1
            else:
                right = midpoint- 1
        return False
  