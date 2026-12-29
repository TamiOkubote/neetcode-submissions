import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left < right:
            midpoint = left + (right - left) // 2

            total_hours = 0

            for pile in piles:
                # Calculate hours needed at speed midpoint
                hours = math.ceil(pile / midpoint)
                # Add to total_hours
                total_hours += hours
            # If total_hours exceeds h:
            if total_hours > h:
                # Search faster speeds
                left = midpoint + 1
            # Otherwise:
            else:
                # Search slower speeds, keeping midpoint
                right = midpoint

        # Return the minimum feasible speed
        if left == right:
            return right

        