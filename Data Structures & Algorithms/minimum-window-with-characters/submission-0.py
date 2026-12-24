class Solution:
    def minWindow(self, s: str, t: str) -> str:
        leftPointer = 0
        rightPointer = 0
        output = ""
        targetCount = {}
        windowCount = {}

        if len(t) > len(s):
            return ""

        for character in t:
           targetCount[character] = targetCount.get(character, 0) + 1

        required = len(targetCount)
        formed = 0
        min_length = float("inf")
        while rightPointer < len(s):
            windowCount[s[rightPointer]] = windowCount.get(s[rightPointer], 0) + 1
            # Check while a character requirement is satisfied
            if (s[rightPointer] in targetCount) and (windowCount[s[rightPointer]] == targetCount[s[rightPointer]]):
                formed += 1
            while formed == required:
                # Calculate the current window length
                window_length = rightPointer - leftPointer + 1
                # Update the shortest substring found
                if window_length < min_length:
                    min_length = window_length
                    output = s[leftPointer:rightPointer + 1]
                # Remove the leftmost character from the window
                windowCount[s[leftPointer]] = windowCount.get(s[leftPointer], 0) - 1
                # Update formed if a requirement becomes unsatisfied
                if (s[leftPointer] in targetCount) and (windowCount[s[leftPointer]] < targetCount[s[leftPointer]]):
                    formed -= 1
                # Move leftPointer
                leftPointer += 1

            # Move rightPointer forward
            rightPointer += 1

        return output
