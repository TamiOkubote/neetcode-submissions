class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #initialise results list
        results = []
        #sort list
        nums.sort()
        for i in range(len(nums)):
            if (i > 0) and (nums[i] == nums[i - 1]):
                continue

            leftPointer = i + 1
            rightPointer = len(nums) - 1

            while leftPointer < rightPointer:
                current_sum = nums[i] + nums[leftPointer] + nums[rightPointer]
                if current_sum == 0:
                    results_list = [nums[i], nums[leftPointer], nums[rightPointer]]
                    results.append(results_list)

                    leftPointer += 1
                    rightPointer -= 1

                    while (leftPointer < rightPointer) and (nums[leftPointer] == nums[leftPointer - 1]):
                        leftPointer += 1

                elif current_sum < 0:
                    leftPointer += 1
                else:
                    rightPointer -= 1
            
        return results