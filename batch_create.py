import re

# 讀取notebook內容
with open('oh-barnacles.ipynb', 'r', encoding='utf-8') as f:
    content = f.read()

# 批量創建task021到task100
created = 0
for i in range(21, 101):
    # 搜尋每個task的程式碼
    pattern = f'"%%writefile task{i:03d}\\\\.py\\\\n",\\\\n"(.*?)"'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        code = match.group(1)
        # 清理轉義字符
        code = code.replace('\\\\n', '\n').replace('\\\\t', '\t').replace('\\\\"', '"')
        # 寫入檔案
        with open(f'task{i:03d}.py', 'w', encoding='utf-8') as f:
            f.write(code)
        created += 1
        print(f'已創建 task{i:03d}.py')

print(f'總共創建了 {created} 個檔案')
