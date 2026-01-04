import json
import os
from logic import GameLogic

SCORE_FILE = "score.json"

def load_best_score():
    if os.path.exists(SCORE_FILE):
        try:
            with open(SCORE_FILE, "r") as f:
                return json.load(f).get("best_score", 999)
        except (json.JSONDecodeError, FileNotFoundError):
            return 999
    return 999

def save_best_score(score):
    with open(SCORE_FILE, "w") as f:
        json.dump({"best_score": score}, f)

def main():
    game = GameLogic()
    game.start_new_game()
    best_score = load_best_score()
    
    print("\n" + "="*30)
    print("=== 歡迎來到猜數字挑戰賽 (1-100) ===")
    print(f"當前最高紀錄: {best_score} 次")
    print("="*30)
    
    is_done = False
    while not is_done:
        try:
            user_input = input("\n請輸入 1-100 之間的數字 (或輸入 'q' 退出)：")
            if user_input.lower() == 'q':
                print("已中斷遊戲。")
                break
                
            guess = int(user_input)
            
            msg, is_done = game.check_guess(guess)
            print(msg)
            
            if is_done:
                if game.attempts < best_score:
                    print(f"✨ 刷新紀錄！新紀錄是 {game.attempts} 次！")
                    save_best_score(game.attempts)
                
        except ValueError:
            print("❌ 錯誤：請輸入有效的整數數字。")

    print("\n遊戲結束，感謝遊玩！")

if __name__ == "__main__":
    main()
