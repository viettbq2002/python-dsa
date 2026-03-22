from typing import List


def maxArea(height: List[int]) -> int:
    start = 0
    end = len(height) - 1
    max_area = 0

    while start < end:
        width = end - start
        if height[start] < height[end]:
            area = width * height[start]
            start += 1
        else:
            area = width * height[end]
            end -= 1
        max_area = max(max_area, area)

    return max_area


def rotate(nums: List[int] , k: int) -> List[int]:
    r = len(nums) - k
    for i in range(r):
        nums.insert(0,nums.pop())
    return nums
        
        
    
 
   
        