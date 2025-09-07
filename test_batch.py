#!/usr/bin/env python3
"""
批量測試task程式的正確性
使用方法: 
  python test_batch.py                    # 測試所有task
  python test_batch.py 1 2 3             # 測試指定的task
  python test_batch.py 1-10               # 測試範圍內的task
"""

import sys
import os
import json
import copy
import importlib.util
import traceback
from pathlib import Path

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
    try:
        # 載入task模組
        spec = importlib.util.spec_from_file_location("task_module", task_file_path)
        if spec is None:
            return False, "無法載入task檔案"
        
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        if not hasattr(module, "p"):
            return False, "找不到函式 p()"
        
        program = getattr(module, "p")
        if not callable(program):
            return False, "函式 p() 不可呼叫"
        
        def verify(example_subset):
            right, wrong = 0, 0
            
            for example in example_subset:
                example_copy = copy.deepcopy(example)
                try:
                    result = program(example_copy["input"])
                    if result == example_copy["output"]:
                        right += 1
                    else:
                        wrong += 1
                except Exception:
                    wrong += 1
            
            return right, wrong
        
        # 測試train和test範例
        train_test_examples = examples.get("train", []) + examples.get("test", [])
        arc_agi_right, arc_agi_wrong = verify(train_test_examples)
        
        # 測試arc-gen範例
        arc_gen_examples = examples.get("arc-gen", [])
        arc_gen_right, arc_gen_wrong = verify(arc_gen_examples)
        
        total_right = arc_agi_right + arc_gen_right
        total_wrong = arc_agi_wrong + arc_gen_wrong
        
        return total_wrong == 0, f"ARC-AGI: {arc_agi_right}/{arc_agi_right + arc_agi_wrong}, ARC-GEN: {arc_gen_right}/{arc_gen_right + arc_gen_wrong}"
        
    except Exception as e:
        return False, f"執行錯誤: {str(e)}"

def test_task(task_num):
    """測試指定編號的task"""
    task_file = f"task{task_num:03d}.py"
    
    if not os.path.exists(task_file):
        return False, "檔案不存在"
    
    try:
        # 載入測試範例
        examples = load_examples_local(task_num)
        
        # 執行驗證
        success, message = verify_program_local(task_num, examples, task_file)
        
        return success, message
        
    except Exception as e:
        return False, f"載入錯誤: {str(e)}"

def parse_task_range(task_str):
    """解析task範圍，例如 "1-10" 或 "1,2,3" """
    if '-' in task_str:
        start, end = map(int, task_str.split('-'))
        return list(range(start, end + 1))
    else:
        return [int(x.strip()) for x in task_str.split(',')]

def main():
    if len(sys.argv) == 1:
        # 測試所有task
        task_files = [f for f in os.listdir('.') if f.startswith('task') and f.endswith('.py') and f != 'test_task.py' and f != 'test_batch.py']
        task_numbers = []
        for task_file in task_files:
            try:
                task_num = int(task_file.replace('task', '').replace('.py', ''))
                task_numbers.append(task_num)
            except ValueError:
                continue
        task_numbers.sort()
    else:
        # 解析命令行參數
        task_numbers = []
        for arg in sys.argv[1:]:
            if '-' in arg:
                task_numbers.extend(parse_task_range(arg))
            else:
                task_numbers.append(int(arg))
        task_numbers = sorted(set(task_numbers))  # 去重並排序
    
    print(f"🧪 開始測試 {len(task_numbers)} 個task...")
    print("=" * 60)
    
    results = {}
    passed = 0
    failed = 0
    
    for task_num in task_numbers:
        print(f"測試 task{task_num:03d}...", end=" ")
        
        success, message = test_task(task_num)
        results[task_num] = (success, message)
        
        if success:
            print(f"✅ 通過 - {message}")
            passed += 1
        else:
            print(f"❌ 失敗 - {message}")
            failed += 1
    
    print("=" * 60)
    print(f"測試總結:")
    print(f"總共: {len(task_numbers)} 個task")
    print(f"通過: {passed} 個")
    print(f"失敗: {failed} 個")
    print(f"成功率: {passed/len(task_numbers)*100:.1f}%")
    
    if failed > 0:
        print(f"\n失敗的task:")
        for task_num, (success, message) in results.items():
            if not success:
                print(f"  task{task_num:03d}: {message}")

if __name__ == "__main__":
    main()
