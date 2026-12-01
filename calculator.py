# HW05 Calculator

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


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
        try:
            print("結果：", divide(a, b))
        except ValueError as e:
            print("錯誤：", e)
    else:
        print("錯誤：不支援的運算符號")
