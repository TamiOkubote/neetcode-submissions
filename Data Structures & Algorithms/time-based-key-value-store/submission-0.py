class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # Create a list if the key doesn't exist
        self.store.setdefault(key, [])
        # Append [value, timestamp] to its list
        self.store[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # Retrieve entries for the requested key
        entries = self.store.get(key, [])
        # Initialise left and right pointers, and output as ""
        left = 0
        right = len(entries) - 1
        output = ""

        while left <= right:
            # Calculate midpoint
            midpoint = left + (right - left) // 2

            # Read the midpoint entry's timestamp
            midpoint_timestamp = entries[midpoint][1]
            # If stored timestamp <= requested timestamp:
            if midpoint_timestamp <= timestamp:
                # Save its value
                output = entries[midpoint][0]
                # Search for a later valid timestamp
                left = midpoint + 1
            # Otherwise:
            else:
                # Search earlier timestamps
                right = midpoint - 1

        return output