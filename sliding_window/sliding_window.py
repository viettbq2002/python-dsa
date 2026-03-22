# window length = (r-l) + 1
# variable size
def lengthOfLongestSubstring(s: str):
    longest = 0
    sett = set()
    left = 0
    n = len(s)
    for right in range(n):
        while s[right] in sett:
            sett.remove(s[left])
            left += 1
        sett.add(s[right])
        w_sizes = (right - left) + 1
        longest = max(longest, w_sizes)
    return longest


# fixed size
def findMaxAvg(nums, k):
    n = len(nums)
    cur_sum = sum(nums[:k])
    max_sum = cur_sum
    for i in range(k, n):
        cur_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, cur_sum)
    return max_sum / k
