def square(num):
    return num * num

try:
    number = int(input("请输入整数："))
    print(square(number))
except ValueError:
    print("输入错误，请输入整数")

