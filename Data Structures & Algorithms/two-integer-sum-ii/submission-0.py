class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #initialise 2 pointers, 1 at the statt of the array and one at the end
        leftPointer = 0
        rightPointer = len(numbers) - 1
        #while loop to iterate through list, with 1 pointer appending values in set, and next pointer checking for...?
        while leftPointer < rightPointer:
            current_sum = numbers[leftPointer] + numbers[rightPointer]
            #set complement = target - numbers[i] and check if complement is in set
            if current_sum == target:
                return [leftPointer + 1, rightPointer + 1]
            elif current_sum < target:
                leftPointer += 1
            elif current_sum > target:
                rightPointer -= 1
        #if so, then return the array indexes (with smaller index first) else return False/empty array/None
        return []
        