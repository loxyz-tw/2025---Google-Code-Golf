#!/usr/bin/env python3
"""
測試task程式的正確性
使用方法: python test_task.py <task_number>
例如: python test_task.py 1
"""

import sys
import os
import shutil
import json
import copy
import importlib.util
import traceback

def load_examples_local(task_num):
    """本地版本的load_examples函式"""
    task_file = f"task/task{task_num:03d}.json"
    
    if not os.path.exists(task_file):
        raise FileNotFoundError(f"找不到檔案: {task_file}")
    
    with open(task_file, 'r') as f:
        data = json.load(f)
    
    return data

def verify_program_local(task_num, examples, task_file_path):
    """本地版本的verify_program函式"""
    # 載入task模組
    spec = importlib.util.spec_from_file_location("task_module", task_file_path)
    if spec is None:
        print("❌ 無法載入task檔案")
        return False
    
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    
    if not hasattr(module, "p"):
        print("❌ 找不到函式 p()")
        return False
    
    program = getattr(module, "p")
    if not callable(program):
        print("❌ 函式 p() 不可呼叫")
        return False
    
    print()
    
    def verify(example_subset, subset_name):
        right, wrong, expected, error = 0, 0, None, ""
        
        for example in example_subset:
            example_copy = copy.deepcopy(example)
            try:
                result = program(example_copy["input"])
                if result == example_copy["output"]:
                    right += 1
                else:
                    expected = copy.deepcopy(example)
                    wrong += 1
            except Exception as e:
                error = traceback.format_exc()
                wrong += 1
        
        if error:
            print(f"❌ 執行錯誤: {error}")
        
        print(f"{subset_name}: {right} 通過, {wrong} 失敗")
        return right, wrong, expected
    
    # 測試train和test範例
    train_test_examples = examples.get("train", []) + examples.get("test", [])
    arc_agi_right, arc_agi_wrong, arc_agi_expected = verify(train_test_examples, "ARC-AGI範例")
    
    # 測試arc-gen範例
    arc_gen_examples = examples.get("arc-gen", [])
    arc_gen_right, arc_gen_wrong, arc_gen_expected = verify(arc_gen_examples, "ARC-GEN範例")
    
    print()
    
    total_right = arc_agi_right + arc_gen_right
    total_wrong = arc_agi_wrong + arc_gen_wrong
    
    if total_wrong == 0:
        print("✅ 程式準備好提交！")
        print(f"所有 {total_right} 個測試都通過了")
    else:
        print("❌ 程式尚未準備好提交")
        print(f"總共 {total_wrong} 個測試失敗")
        
        # 顯示第一個失敗的範例
        expected = arc_agi_expected if arc_agi_expected else arc_gen_expected
        if expected:
            print(f"\n失敗範例:")
            print(f"輸入: {expected['input']}")
            print(f"期望輸出: {expected['output']}")
            try:
                actual_output = program(copy.deepcopy(expected['input']))
                print(f"實際輸出: {actual_output}")
            except Exception as e:
                print(f"實際輸出: 執行錯誤 - {e}")
    
    return total_wrong == 0

def test_task(task_num):
    """測試指定編號的task"""
    task_file = f"task{task_num:03d}.py"
    
    if not os.path.exists(task_file):
        print(f"❌ 檔案 {task_file} 不存在")
        return False
    
    try:
        print(f"🧪 測試 {task_file}...")
        print(f"載入測試範例...")
        
        # 載入測試範例
        examples = load_examples_local(task_num)
        
        print(f"開始驗證程式...")
        
        # 執行驗證
        success = verify_program_local(task_num, examples, task_file)
        
        if success:
            print(f"✅ 測試完成 - 所有測試通過")
        else:
            print(f"❌ 測試完成 - 有測試失敗")
        
        return success
        
    except Exception as e:
        print(f"❌ 測試時發生錯誤: {e}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("使用方法: python test_task.py <task_number>")
        print("例如: python test_task.py 1")
        sys.exit(1)
    
    try:
        task_num = int(sys.argv[1])
        test_task(task_num)
    except ValueError:
        print("錯誤: task編號必須是數字")
        sys.exit(1)
