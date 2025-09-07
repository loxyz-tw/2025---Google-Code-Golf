#!/usr/bin/env python3
"""
測試單個task程式的正確性
使用方法: python test_single.py <task_number>
例如: python test_single.py 1
"""

import sys
import os
import shutil

# 添加code_golf_utils到路徑
sys.path.append("code_golf_utils")

def test_task(task_num):
    """測試指定編號的task"""
    task_file = f"task{task_num:03d}.py"
    
    if not os.path.exists(task_file):
        print(f"❌ 檔案 {task_file} 不存在")
        return False
    
    try:
        # 複製task檔案到task.py（verify_program需要這個檔案名）
        shutil.copy(task_file, "task.py")
        
        # 導入必要的函式
        from code_golf_utils import load_examples, verify_program
        
        print(f"🧪 測試 {task_file}...")
        print(f"載入測試範例...")
        
        # 載入測試範例
        examples = load_examples(task_num)
        
        print(f"開始驗證程式...")
        
        # 執行驗證
        verify_program(task_num, examples)
        
        print(f"✅ 測試完成")
        return True
        
    except Exception as e:
        print(f"❌ 測試時發生錯誤: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # 清理臨時檔案
        if os.path.exists("task.py"):
            os.remove("task.py")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("使用方法: python test_single.py <task_number>")
        print("例如: python test_single.py 1")
        sys.exit(1)
    
    try:
        task_num = int(sys.argv[1])
        test_task(task_num)
    except ValueError:
        print("錯誤: task編號必須是數字")
        sys.exit(1)
