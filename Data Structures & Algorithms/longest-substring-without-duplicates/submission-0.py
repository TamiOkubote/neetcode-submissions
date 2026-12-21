class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #initialise 2 pointers, with both pointers at 0
        leftPointer = 0
        rightPointer = 0
        #initialise a set
        duplicates = set()
        #initialise maxLength
        maxLength = 0
        #while loop for while the right pointer is < than the length of the string
        while rightPointer < len(s):
            # if statement to check is character in set - check for duplicates
            while s[rightPointer] in duplicates:
                duplicates.remove(s[leftPointer])
                leftPointer += 1
            #add character to list
            duplicates.add(s[rightPointer])
            #update maxLentgth of current valid window
            maxLength = max(maxLength, rightPointer - leftPointer + 1)
            #out of if statement, increment right pointer by one
            rightPointer += 1
        #return maxLength
        return maxLength

        