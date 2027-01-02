class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Create an empty set
        seen = set()

        # Loop through each number
        for num in nums:

            # Check if we've seen this number before
            if num in seen:
                return True  # Duplicate found

            # Remember the number
            seen.add(num)

        # No duplicates found
        return False


        