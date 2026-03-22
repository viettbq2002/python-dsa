class SlidingWindow:
    @staticmethod
    def longest_uniform_subArray(arr):
        """
        Find the length of the longest sub-array with the same value in each position.
        
        Args: 
            arr: List[int] - input array of integers
        Returns: 
            int - length of the longest uniform sub-array
        """
        max_length = 0
        left = 0

        for right in range(len(arr)):
            if arr[right] != arr[left]:
                left = right
            max_length = max(max_length, right - left + 1)

        return max_length
