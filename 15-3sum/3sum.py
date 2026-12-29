class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # Sort the array so we can use two pointers and easily skip duplicates
        nums.sort()
        
        triplets = []
        n = len(nums)
        
        # Iterate through the array, fixing the first number of the triplet
        for i in range(n - 2):
            # If the current number is positive, no three numbers from here can sum to 0
            if nums[i] > 0:
                break
            
            # Skip duplicate values for the first number
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            # Set up two pointers for the remaining part of the array
            left = i + 1
            right = n - 1
            
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]
                
                if current_sum < 0:
                    # Sum is too small, move the left pointer right to increase it
                    left += 1
                elif current_sum > 0:
                    # Sum is too large, move the right pointer left to decrease it
                    right -= 1
                else:
                    # Found a valid triplet
                    triplets.append([nums[i], nums[left], nums[right]])
                    
                    # Skip duplicate values for the second number
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    
                    # Skip duplicate values for the third number
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    
                    # Move both pointers inward to look for the next unique pair
                    left += 1
                    right -= 1
                    
        return triplets