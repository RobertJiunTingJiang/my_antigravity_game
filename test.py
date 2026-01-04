# test.py - 練習 Debug 的好夥伴
# 💡 提示：請在第 10, 15, 20 行設置中斷點 (Breakpoint)，觀察變數數值的變化

def debug_practice():
    print("--- 偵錯練習開始 ---")
    
    # 1. 數值累加練習
    total_sum = 0
    numbers = [10, 20, 30, 40]
    
    print("準備進入迴圈...")
    for num in numbers:
        total_sum += num
        # 在這裡暫停，觀察 total_sum 如何隨著 num 增加
        print(f"目前數字: {num}, 累加結果: {total_sum}")

    # 2. 字串與清單操作
    message = "Hello"
    fruits = ["蘋果", "香蕉", "橘子"]
    
    print("\n修改字串與清單...")
    message = message + ", AntiGravity!"
    fruits.append("西瓜")
    
    # 在這裡暫停，檢查 message 和 fruits 的最新內容
    print(f"最終訊息: {message}")
    print(f"水果清單: {fruits}")

    # 3. 簡單的邏輯判斷
    is_learning_python = True
    score = 100
    
    if is_learning_python and score >= 60:
        status = "學習進度優良"
    else:
        status = "繼續加油"

    print(f"\n最終狀態: {status}")
    print("--- 偵錯練習結束 ---")

if __name__ == "__main__":
    debug_practice()
