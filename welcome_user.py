name = input("請輸入您的名字：").strip()

if not name:
    print("請輸入有效名字")
else:
    print(f"歡迎你，{name}")
    
    try:
        # 嘗試將輸入轉換為整數
        age = int(input("請輸入您的年齡："))
        print(f"原來你今年 {age} 歲！")
    except ValueError:
        # 如果轉換失敗（輸入非數字），執行這裡
        print("錯誤：請輸入有效的數字作為年齡。")
