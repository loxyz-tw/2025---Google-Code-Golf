print("測試腳本執行")
print("目前目錄中的檔案:")
import os
files = [f for f in os.listdir('.') if f.startswith('task') and f.endswith('.py')]
print(f"找到 {len(files)} 個task檔案")
for f in sorted(files):
    print(f"  {f}")
