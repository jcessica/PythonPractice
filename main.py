from solution import Solution  # Make sure your class is in solution.py

def run_tests():
    sol = Solution()
    
    # List of test cases: (nums, target, expected)
    test_cases = [
        # Basic tests
        ([2,7,11,15], 9, [0,1]),
        ([3,2,4], 6, [1,2]),
        ([3,3], 6, [0,1]),
        
        # Duplicates and multiple possibilities
        ([1,5,7,5], 10, [1,3]),
        
        # Negative numbers
        ([-3,4,3,90], 0, [0,2]),
        
        # Target with large numbers
        ([1000000, 500000, 500000], 1000000, [1,2]),
        
        # Edge case: single solution
        ([1,2,3,4,5], 9, [3,4])
    ]
    
    for idx, (nums, target, expected) in enumerate(test_cases):
        result = sol.twoSum(nums, target)
        if sorted(result) == sorted(expected):
            print(f"Test {idx+1} passed ")
        else:
            print(f"Test {idx+1} failed : nums={nums}, target={target}, got {result}, expected {expected}")

if __name__ == "__main__":
    run_tests()
