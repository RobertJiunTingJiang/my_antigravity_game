class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name}")

# 建立一個物件
person1 = Person("AntiGravity", 25)

# 呼叫方法
person1.greet()
