# HW05 Calculator
# 原始計算機程式（User A）

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


# 主程式
if __name__ == "__main__":
    print("===== Calculator =====")

    a = float(input("請輸入第一個數字："))
    operator = input("請輸入運算符號 (+, -, *, /)：")
    b = float(input("請輸入第二個數字："))

    if operator == "+":
        print("結果：", add(a, b))

    elif operator == "-":
        print("結果：", subtract(a, b))

    elif operator == "*":
        print("結果：", multiply(a, b))

    elif operator == "/":
        print("結果：", divide(a, b))

    else:
        print("錯誤：不支援的運算符號")
