#!/usr/bin/env python3
import re
import json

# 讀取notebook檔案
with open('oh-barnacles.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# 提取所有程式碼cell
code_cells = []
for cell in notebook['cells']:
    if cell['cell_type'] == 'code' and 'source' in cell:
        source = ''.join(cell['source'])
        if '%%writefile task' in source:
            code_cells.append(source)

# 解析並創建檔案
created_count = 0
for cell_source in code_cells:
    lines = cell_source.split('\n')
    if len(lines) >= 2 and '%%writefile task' in lines[0]:
        filename = lines[0].replace('%%writefile ', '').strip()
        if filename.startswith('task') and filename.endswith('.py'):
            # 提取task編號
            task_num = int(filename.replace('task', '').replace('.py', ''))
            if 101 <= task_num <= 400:
                # 合併程式碼行
                code = '\n'.join(lines[1:])
                # 寫入檔案
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(code)
                print(f'已創建 {filename}')
                created_count += 1

print(f'\n總共創建了 {created_count} 個檔案')
