#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试安全数值解析函数
"""

import sys
import os

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 设置输出编码
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# 导入要测试的函数
from main import safe_float_parse, safe_int_parse
import math


def test_safe_float_parse():
    """测试 safe_float_parse 函数"""
    print("=" * 60)
    print("测试 safe_float_parse 函数")
    print("=" * 60)
    
    test_cases = [
        # (输入, 预期结果, 描述)
        ("123", 123.0, "正整数"),
        ("123.45", 123.45, "正浮点数"),
        ("-5", -5.0, "负整数"),
        ("-3.14", -3.14, "负浮点数"),
        ("0", 0.0, "零"),
        ("0.0", 0.0, "零浮点数"),
        ("  123  ", 123.0, "带空格的字符串"),
        ("", None, "空字符串"),
        ("   ", None, "只有空格的字符串"),
        ("12.34.56", None, "多个小数点"),
        ("abc", None, "非数字字符串"),
        ("12a34", None, "混合字符串"),
        (None, None, "None 值"),
        (123, None, "非字符串输入（整数）"),
        ("1e3", 1000.0, "科学计数法（正常范围）"),
        ("-1e2", -100.0, "负科学计数法"),
        ("1e309", None, "科学计数法（溢出，inf）"),
        ("-1e309", None, "负科学计数法（溢出，-inf）"),
        ("inf", None, "infinity 字符串"),
        ("nan", None, "NaN 字符串"),
    ]
    
    all_passed = True
    for test_input, expected, description in test_cases:
        try:
            result = safe_float_parse(test_input)
            
            # 比较结果（考虑浮点数精度）
            if expected is None:
                passed = result is None
            elif isinstance(expected, float) and math.isnan(expected):
                passed = result is not None and math.isnan(result)
            else:
                passed = result is not None and abs(result - expected) < 1e-10
            
            if passed:
                print(f"[PASS] {description}: {repr(test_input)} -> {result}")
            else:
                print(f"[FAIL] {description}: {repr(test_input)} -> 预期 {expected}, 实际 {result}")
                all_passed = False
        except Exception as e:
            print(f"[ERROR] {description}: {repr(test_input)} -> 异常: {e}")
            all_passed = False
    
    return all_passed


def test_safe_int_parse():
    """测试 safe_int_parse 函数"""
    print("\n" + "=" * 60)
    print("测试 safe_int_parse 函数")
    print("=" * 60)
    
    test_cases = [
        # (输入, min_value, max_value, 预期结果, 描述)
        ("123", None, None, 123, "正整数"),
        ("-5", None, None, -5, "负整数"),
        ("0", None, None, 0, "零"),
        ("  42  ", None, None, 42, "带空格的字符串"),
        ("", None, None, None, "空字符串"),
        ("   ", None, None, None, "只有空格的字符串"),
        ("12.34", None, None, None, "包含小数点"),
        ("abc", None, None, None, "非数字字符串"),
        (None, None, None, None, "None 值"),
        ("123", 0, None, 123, "正整数，最小值检查（0）"),
        ("-5", 0, None, None, "负整数，最小值检查（0）"),
        ("5", 1, 10, 5, "在范围内"),
        ("0", 1, 10, None, "低于最小值"),
        ("11", 1, 10, None, "高于最大值"),
        ("1", 1, 1, 1, "等于边界值"),
        ("1e3", None, None, None, "科学计数法（不是整数格式）"),
    ]
    
    all_passed = True
    for test_input, min_val, max_val, expected, description in test_cases:
        try:
            result = safe_int_parse(test_input, min_value=min_val, max_value=max_val)
            
            passed = (result == expected)
            
            if passed:
                print(f"[PASS] {description}: {repr(test_input)} (min={min_val}, max={max_val}) -> {result}")
            else:
                print(f"[FAIL] {description}: {repr(test_input)} (min={min_val}, max={max_val}) -> 预期 {expected}, 实际 {result}")
                all_passed = False
        except Exception as e:
            print(f"[ERROR] {description}: {repr(test_input)} (min={min_val}, max={max_val}) -> 异常: {e}")
            all_passed = False
    
    return all_passed


def test_edge_cases():
    """测试边界情况"""
    print("\n" + "=" * 60)
    print("测试边界情况")
    print("=" * 60)
    
    all_passed = True
    
    # 测试非常大的数字字符串
    large_num = "9" * 1000
    result = safe_float_parse(large_num)
    if result is not None and math.isinf(result):
        print(f"[PASS] 超大数字字符串（溢出）: {large_num[:20]}... -> inf（被正确拒绝）")
        all_passed = False  # 我们希望返回 None，而不是 inf
    elif result is None:
        print(f"[PASS] 超大数字字符串（溢出）: {large_num[:20]}... -> None（正确拒绝）")
    else:
        print(f"[PASS] 超大数字字符串: {large_num[:20]}... -> {result}")
    
    # 测试空字符串和各种空白
    for s in ["", " ", "\t", "\n", "\r\n"]:
        result_float = safe_float_parse(s)
        result_int = safe_int_parse(s)
        if result_float is None and result_int is None:
            print(f"[PASS] 空白字符串 {repr(s)} -> 正确返回 None")
        else:
            print(f"[FAIL] 空白字符串 {repr(s)} -> float={result_float}, int={result_int}")
            all_passed = False
    
    # 测试原始代码的问题场景
    print("\n测试原始代码的问题场景：")
    
    # 问题1: "12.34.56" 在原始代码中
    # 原始逻辑: replace('.', '', 1).isdigit() -> "1234.56".isdigit() -> False
    # 所以原始代码实际上会拒绝它，但逻辑不清晰
    test_input = "12.34.56"
    result = safe_float_parse(test_input)
    if result is None:
        print(f"[PASS] 多个小数点 {repr(test_input)} -> 正确返回 None")
    else:
        print(f"[FAIL] 多个小数点 {repr(test_input)} -> 返回 {result}（应该是 None）")
        all_passed = False
    
    # 问题2: 负数 "-5" 在原始代码中
    # 原始逻辑: replace('.', '', 1).isdigit() -> "-5".isdigit() -> False
    # 所以原始代码会错误地拒绝负数
    test_input = "-5"
    result = safe_float_parse(test_input)
    if result == -5.0:
        print(f"[PASS] 负数 {repr(test_input)} -> 正确返回 {result}")
    else:
        print(f"[FAIL] 负数 {repr(test_input)} -> 返回 {result}（应该是 -5.0）")
        all_passed = False
    
    # 问题3: 科学计数法溢出 "1e309"
    # float("1e309") 会返回 inf
    test_input = "1e309"
    result = safe_float_parse(test_input)
    if result is None:
        print(f"[PASS] 溢出的科学计数法 {repr(test_input)} -> 正确返回 None")
    else:
        print(f"[FAIL] 溢出的科学计数法 {repr(test_input)} -> 返回 {result}（应该是 None）")
        all_passed = False
    
    return all_passed


def main():
    print("=" * 60)
    print("安全数值解析函数测试")
    print("=" * 60)
    
    # 运行所有测试
    test1_passed = test_safe_float_parse()
    test2_passed = test_safe_int_parse()
    test3_passed = test_edge_cases()
    
    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    
    all_passed = test1_passed and test2_passed and test3_passed
    
    if all_passed:
        print("所有测试通过！")
        return 0
    else:
        print("部分测试失败，请检查上面的输出。")
        return 1


if __name__ == '__main__':
    sys.exit(main())