# Google Code Golf 2025 - 測試工具

這個專案包含了Google Code Golf 2025競賽的所有解決方案和測試工具。

## 📁 專案結構

```
Google-Code-Golf/
├── task/                    # 測試範例JSON檔案
├── code_golf_utils/         # 官方工具函式
├── task001.py - task400.py  # 所有解決方案
├── test_task.py            # 單個task詳細測試
├── test_batch.py           # 批量測試工具
├── create_all_tasks.py     # 自動生成task檔案
└── README.md               # 本檔案
```

## 🧪 測試工具使用方法

### 1. 測試單個Task（詳細結果）

```bash
python test_task.py <task_number>
```

**範例：**
```bash
python test_task.py 1        # 測試task001
python test_task.py 25       # 測試task025
```

**輸出內容：**
- 載入測試範例
- 執行驗證程式
- 顯示ARC-AGI和ARC-GEN範例的通過/失敗數量
- 如果有失敗，會顯示失敗範例的詳細資訊（輸入、期望輸出、實際輸出）

### 2. 批量測試多個Task

```bash
python test_batch.py [options]
```

**使用方法：**

```bash
# 測試所有task
python test_batch.py

# 測試指定範圍
python test_batch.py 1-10        # 測試task001到task010
python test_batch.py 50-100      # 測試task050到task100

# 測試指定的task
python test_batch.py 1 2 3       # 測試task001, task002, task003
python test_batch.py 1 5 10 25   # 測試指定的多個task

# 混合使用
python test_batch.py 1-5 10 20-25  # 測試task001-005, task010, task020-025
```

**輸出內容：**
- 簡潔的通過/失敗狀態
- 每個task的測試結果摘要
- 最後的統計總結（總數、通過數、失敗數、成功率）
- 失敗task的列表

### 3. 自動生成Task檔案

```bash
python create_all_tasks.py
```

這個腳本會從`oh-barnacles.ipynb`中提取所有task程式碼並創建對應的.py檔案。

## 📊 測試結果範例

### 單個Task測試結果：
```
🧪 測試 task001.py...
載入測試範例...
開始驗證程式...

ARC-AGI範例: 6 通過, 0 失敗
ARC-GEN範例: 262 通過, 0 失敗

✅ 程式準備好提交！
所有 268 個測試都通過了
```

### 批量測試結果：
```
🧪 開始測試 10 個task...
============================================================
測試 task001... ✅ 通過 - ARC-AGI: 6/6, ARC-GEN: 262/262
測試 task002... ✅ 通過 - ARC-AGI: 6/6, ARC-GEN: 262/262
測試 task003... ✅ 通過 - ARC-AGI: 4/4, ARC-GEN: 261/261
測試 task004... ✅ 通過 - ARC-AGI: 3/3, ARC-GEN: 262/262
測試 task005... ❌ 失敗 - ARC-AGI: 3/4, ARC-GEN: 20/262
...
============================================================
測試總結:
總共: 10 個task
通過: 9 個
失敗: 1 個
成功率: 90.0%

失敗的task:
  task005: ARC-AGI: 3/4, ARC-GEN: 20/262
```

## 🔧 故障排除

### 常見問題：

1. **找不到task檔案**
   ```
   ❌ 檔案 task001.py 不存在
   ```
   **解決方法：** 確保task檔案存在，或使用`create_all_tasks.py`重新生成

2. **找不到JSON測試檔案**
   ```
   FileNotFoundError: 找不到檔案: task/task001.json
   ```
   **解決方法：** 確保`task/`目錄中有對應的JSON檔案

3. **Python模組載入錯誤**
   ```
   ❌ 無法載入task檔案
   ```
   **解決方法：** 檢查task檔案是否有語法錯誤

## 📝 注意事項

- 所有測試腳本都會自動載入對應的JSON測試檔案
- 測試結果會顯示ARC-AGI和ARC-GEN兩種類型的範例
- 如果task有問題，會顯示詳細的失敗資訊
- 建議先測試單個task確認程式正確，再進行批量測試

## 🎯 快速開始

1. **測試前10個task：**
   ```bash
   python test_batch.py 1-10
   ```

2. **詳細測試有問題的task：**
   ```bash
   python test_task.py 5
   ```

3. **測試所有task：**
   ```bash
   python test_batch.py
   ```

## 📈 統計資訊

目前專案包含：
- **400個task檔案** (task001.py - task400.py)
- **400個測試範例** (task001.json - task400.json)
- **3個測試工具** (test_task.py, test_batch.py, create_all_tasks.py)

---

**最後更新：** 2025年9月7日
**版本：** 1.0
