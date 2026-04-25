#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Test script for safe numeric parsing functions
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import functions to test
from main import safe_float_parse, safe_int_parse
import math


def test_safe_float_parse():
    """Test safe_float_parse function"""
    print("=" * 60)
    print("Testing safe_float_parse function")
    print("=" * 60)
    
    test_cases = [
        # (input, expected_result, description)
        ("123", 123.0, "Positive integer"),
        ("123.45", 123.45, "Positive float"),
        ("-5", -5.0, "Negative integer"),
        ("-3.14", -3.14, "Negative float"),
        ("0", 0.0, "Zero"),
        ("0.0", 0.0, "Zero float"),
        ("  123  ", 123.0, "String with spaces"),
        ("", None, "Empty string"),
        ("   ", None, "Whitespace only"),
        ("12.34.56", None, "Multiple decimal points"),
        ("abc", None, "Non-numeric string"),
        ("12a34", None, "Mixed string"),
        (None, None, "None value"),
        (123, None, "Non-string input (int)"),
        ("1e3", 1000.0, "Scientific notation (normal range)"),
        ("-1e2", -100.0, "Negative scientific notation"),
        ("1e309", None, "Scientific notation (overflow to inf)"),
        ("-1e309", None, "Negative scientific notation (overflow to -inf)"),
        ("inf", None, "Infinity string"),
        ("nan", None, "NaN string"),
    ]
    
    all_passed = True
    for test_input, expected, description in test_cases:
        try:
            result = safe_float_parse(test_input)
            
            # Compare results (considering float precision)
            if expected is None:
                passed = result is None
            elif isinstance(expected, float) and math.isnan(expected):
                passed = result is not None and math.isnan(result)
            else:
                passed = result is not None and abs(result - expected) < 1e-10
            
            if passed:
                print(f"[PASS] {description}: {repr(test_input)} -> {result}")
            else:
                print(f"[FAIL] {description}: {repr(test_input)} -> Expected {expected}, Got {result}")
                all_passed = False
        except Exception as e:
            print(f"[ERROR] {description}: {repr(test_input)} -> Exception: {e}")
            all_passed = False
    
    return all_passed


def test_safe_int_parse():
    """Test safe_int_parse function"""
    print("\n" + "=" * 60)
    print("Testing safe_int_parse function")
    print("=" * 60)
    
    test_cases = [
        # (input, min_value, max_value, expected_result, description)
        ("123", None, None, 123, "Positive integer"),
        ("-5", None, None, -5, "Negative integer"),
        ("0", None, None, 0, "Zero"),
        ("  42  ", None, None, 42, "String with spaces"),
        ("", None, None, None, "Empty string"),
        ("   ", None, None, None, "Whitespace only"),
        ("12.34", None, None, None, "Contains decimal point"),
        ("abc", None, None, None, "Non-numeric string"),
        (None, None, None, None, "None value"),
        ("123", 0, None, 123, "Positive int with min check (0)"),
        ("-5", 0, None, None, "Negative int with min check (0)"),
        ("5", 1, 10, 5, "Within range"),
        ("0", 1, 10, None, "Below min value"),
        ("11", 1, 10, None, "Above max value"),
        ("1", 1, 1, 1, "Equal to boundary"),
        ("1e3", None, None, None, "Scientific notation (not integer format)"),
    ]
    
    all_passed = True
    for test_input, min_val, max_val, expected, description in test_cases:
        try:
            result = safe_int_parse(test_input, min_value=min_val, max_value=max_val)
            
            passed = (result == expected)
            
            if passed:
                print(f"[PASS] {description}: {repr(test_input)} (min={min_val}, max={max_val}) -> {result}")
            else:
                print(f"[FAIL] {description}: {repr(test_input)} (min={min_val}, max={max_val}) -> Expected {expected}, Got {result}")
                all_passed = False
        except Exception as e:
            print(f"[ERROR] {description}: {repr(test_input)} (min={min_val}, max={max_val}) -> Exception: {e}")
            all_passed = False
    
    return all_passed


def test_edge_cases():
    """Test edge cases"""
    print("\n" + "=" * 60)
    print("Testing edge cases")
    print("=" * 60)
    
    all_passed = True
    
    # Test very large number string
    large_num = "9" * 1000
    result = safe_float_parse(large_num)
    if result is None:
        print(f"[PASS] Very large number string (overflow): {large_num[:20]}... -> None (correctly rejected)")
    elif result is not None and math.isinf(result):
        print(f"[FAIL] Very large number string: {large_num[:20]}... -> inf (should be None)")
        all_passed = False
    else:
        print(f"[PASS] Very large number string: {large_num[:20]}... -> {result}")
    
    # Test empty strings and various whitespace
    for s in ["", " ", "\t", "\n", "\r\n"]:
        result_float = safe_float_parse(s)
        result_int = safe_int_parse(s)
        if result_float is None and result_int is None:
            print(f"[PASS] Whitespace string {repr(s)} -> Correctly returns None")
        else:
            print(f"[FAIL] Whitespace string {repr(s)} -> float={result_float}, int={result_int}")
            all_passed = False
    
    # Test original problem scenarios
    print("\nTesting original code problem scenarios:")
    
    # Problem 1: "12.34.56"
    test_input = "12.34.56"
    result = safe_float_parse(test_input)
    if result is None:
        print(f"[PASS] Multiple decimals {repr(test_input)} -> Correctly returns None")
    else:
        print(f"[FAIL] Multiple decimals {repr(test_input)} -> Returns {result} (should be None)")
        all_passed = False
    
    # Problem 2: Negative number "-5"
    test_input = "-5"
    result = safe_float_parse(test_input)
    if result == -5.0:
        print(f"[PASS] Negative number {repr(test_input)} -> Correctly returns {result}")
    else:
        print(f"[FAIL] Negative number {repr(test_input)} -> Returns {result} (should be -5.0)")
        all_passed = False
    
    # Problem 3: Overflow scientific notation "1e309"
    test_input = "1e309"
    result = safe_float_parse(test_input)
    if result is None:
        print(f"[PASS] Overflow scientific notation {repr(test_input)} -> Correctly returns None")
    else:
        print(f"[FAIL] Overflow scientific notation {repr(test_input)} -> Returns {result} (should be None)")
        all_passed = False
    
    return all_passed


def main():
    print("=" * 60)
    print("Safe Numeric Parsing Functions Test")
    print("=" * 60)
    
    # Run all tests
    test1_passed = test_safe_float_parse()
    test2_passed = test_safe_int_parse()
    test3_passed = test_edge_cases()
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Results Summary")
    print("=" * 60)
    
    all_passed = test1_passed and test2_passed and test3_passed
    
    if all_passed:
        print("All tests passed!")
        return 0
    else:
        print("Some tests failed. Please check the output above.")
        return 1


if __name__ == '__main__':
    sys.exit(main())