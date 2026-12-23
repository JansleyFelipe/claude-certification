import math
from main import calculate_pi_to_5_digits


def test_pi_calculation():
    """Test the pi calculation function"""
    calculated_pi = calculate_pi_to_5_digits()
    
    # Pi to 5 decimal places should be 3.14159
    expected_pi = 3.14159
    
    print("=" * 50)
    print("Testing pi calculation to 5th digit")
    print("=" * 50)
    print(f"Calculated pi: {calculated_pi}")
    print(f"Expected pi:   {expected_pi}")
    print(f"Math library:  {math.pi}")
    print()
    
    # Check if the result matches to 5 decimal places
    calculated_rounded = round(calculated_pi, 5)
    
    print(f"Calculated pi (rounded to 5 decimals): {calculated_rounded}")
    print(f"Expected pi (to 5 decimals):           {expected_pi}")
    print()
    
    # Test 1: Check if rounded to 5 decimals matches expected value
    assert calculated_rounded == expected_pi, f"Expected {expected_pi}, but got {calculated_rounded}"
    print("✓ Test 1 PASSED: Pi rounded to 5 decimals matches 3.14159")
    print()
    
    # Test 2: Check if the first 5 digits match
    calculated_str = f"{calculated_pi:.5f}"
    print(f"First 5 digits check: {calculated_str}")
    assert calculated_str == "3.14159", f"First 5 digits don't match"
    print("✓ Test 2 PASSED: First 5 digits are correct (3.14159)")
    print()
    
    # Test 3: Check accuracy with math.pi
    difference = abs(calculated_pi - math.pi)
    print(f"Difference from math.pi: {difference}")
    assert difference < 0.000001, "Difference from math.pi is too large"
    print("✓ Test 3 PASSED: Calculated value is very close to math.pi")
    print()
    
    # Test 4: Check if it's a float
    assert isinstance(calculated_pi, float), "Result should be a float"
    print("✓ Test 4 PASSED: Return type is float")
    print()
    
    print("=" * 50)
    print("All tests passed! ✓")
    print("=" * 50)


if __name__ == "__main__":
    test_pi_calculation()
