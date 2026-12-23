class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        leftPointer = 0
        rightPointer = len(s1) - 1
        targetCount = {}
        windowCount = {}
        window = s2[leftPointer:rightPointer + 1]
        for character in s1:
           targetCount[character] = targetCount.get(character, 0) + 1
        for character in window:
            windowCount[character] = windowCount.get(character, 0) + 1
        while rightPointer < len(s2):
            if targetCount == windowCount:
                return True
            if rightPointer + 1 >= len(s2):
                    break
            windowCount[s2[leftPointer]] = windowCount.get(s2[leftPointer], 0) - 1
            if windowCount[s2[leftPointer]] == 0:
                del windowCount[s2[leftPointer]]
            windowCount[s2[rightPointer + 1]] = windowCount.get(s2[rightPointer + 1], 0 ) + 1
            leftPointer += 1
            rightPointer += 1
        return False
        