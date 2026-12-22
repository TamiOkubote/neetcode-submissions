class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #initialise two pointers, both at the start of the string
        leftPointer = 0
        rightPointer = 0
        #initialise the max length
        max_length = 0
        max_frequency = 0
        characterCount = {}
        #while loop for while the right pointer is < to the length of the string
        while rightPointer < len(s):
            character = s[rightPointer]
            # Determine the frequency of the most common character
            characterCount[character] = characterCount.get(character, 0) + 1
            max_frequency = max(characterCount.values())
            while ((rightPointer - leftPointer + 1) - max_frequency) > k:
                characterCount[s[leftPointer]] -= 1
                leftPointer += 1
            #calculate current window length and compare with previous max
            current_length = rightPointer - leftPointer + 1
            max_length = max(max_length, current_length)
            rightPointer += 1
        #return max Length
        return max_length