class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Pair sorted positions and speeds together
        sorted_cars = sorted(zip(position, speed), reverse=True)
        # Initialise a stack for fleet arrival times
        fleet_count = []
        # Iterate through the sorted cars
        for pos, velocity in sorted_cars:
            # Calculate each car's time to reach the destination
            time = (target - pos) / velocity
            # Decide whether it joins the fleet ahead
            if not fleet_count or time > fleet_count[-1] :
                fleet_count.append(time)
            # or starts a new fleet
            

        # Return the number of fleets
        return len(fleet_count)