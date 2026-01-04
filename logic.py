import random

class GameLogic:
    def __init__(self):
        self.target_number = 0
        self.attempts = 0

    def start_new_game(self):
        """初始化新遊戲"""
        self.target_number = random.randint(1, 100)
        self.attempts = 0

    def check_guess(self, guess):
        """
        判斷使用者的輸入
        回傳: (結果字串, 是否結束)
        """
        self.attempts += 1
        if guess < self.target_number:
            return "太小了！再試一次。", False
        elif guess > self.target_number:
            return "太大了！再試一次。", False
        else:
            return f"恭喜答對！總共花了 {self.attempts} 次。", True
