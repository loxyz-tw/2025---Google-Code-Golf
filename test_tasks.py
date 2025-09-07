#!/usr/bin/env python3
"""
測試所有task程式的正確性
"""

import sys
import os
import shutil
import importlib.util
import traceback
from pathlib import Path

# 添加code_golf_utils到路徑
sys.path.append("code_golf_utils")
from code_golf_utils import load_examples, verify_program

def test_single_task(task_num):
    """測試單個task"""
    task_file = f"task{task_num:03d}.py"
    
    if not os.path.exists(task_file):
        print(f"❌ {task_file} 不存在")
        return False
    
    try:
        # 複製task檔案到task.py
        shutil.copy(task_file, "task.py")
        
        # 載入測試範例
        examples = load_examples(task_num)
        
        print(f"\n🧪 測試 {task_file}...")
        
        # 執行驗證
        verify_program(task_num, examples)
        
        return True
        
    except Exception as e:
        print(f"❌ 測試 {task_file} 時發生錯誤: {e}")
        traceback.print_exc()
        return False
    finally:
        # 清理臨時檔案
        if os.path.exists("task.py"):
            os.remove("task.py")

def test_all_tasks():
    """測試所有task"""
    # 找到所有task檔案
    task_files = [f for f in os.listdir('.') if f.startswith('task') and f.endswith('.py') and f != 'test_tasks.py']
    task_files.sort()
    
    print(f"找到 {len(task_files)} 個task檔案")
    
    results = {}
    
    for task_file in task_files:
        # 提取task編號
        task_num = int(task_file.replace('task', '').replace('.py', ''))
        
        print(f"\n{'='*50}")
        print(f"測試 Task {task_num:03d}")
        print(f"{'='*50}")
        
        success = test_single_task(task_num)
        results[task_num] = success
    
    # 顯示總結
    print(f"\n{'='*50}")
    print("測試總結")
    print(f"{'='*50}")
    
    passed = sum(1 for success in results.values() if success)
    total = len(results)
    
    print(f"總共測試: {total} 個task")
    print(f"通過: {passed} 個")
    print(f"失敗: {total - passed} 個")
    print(f"成功率: {passed/total*100:.1f}%")
    
    if total - passed > 0:
        print(f"\n失敗的task:")
        for task_num, success in results.items():
            if not success:
                print(f"  - task{task_num:03d}.py")

def test_specific_tasks(task_numbers):
    """測試指定的task"""
    for task_num in task_numbers:
        print(f"\n{'='*50}")
        print(f"測試 Task {task_num:03d}")
        print(f"{'='*50}")
        
        test_single_task(task_num)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # 測試指定的task
        task_numbers = [int(arg) for arg in sys.argv[1:]]
        test_specific_tasks(task_numbers)
    else:
        # 測試所有task
        test_all_tasks()
