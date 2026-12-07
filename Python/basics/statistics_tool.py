def calculate_num(numbers):
    total = sum(numbers)
    length = len(numbers)
    bar = total / length
    return bar

def find_max(numbers):
    a = numbers[0]
    for i in numbers:
        if i >= a:
            a=i
    return a

def find_min(numbers):
    a = numbers[0]
    for i in numbers:
        if i <= a:
            a=i
    return a

try:
    numbers = list(map(int,input("输入一组整数，以空格分隔：").split()))
    if not numbers:
        print("列表不能为空！")
    else:
        print("平均值：",calculate_num(numbers))
        print("最大值：",find_max(numbers))
        print("最小值：",find_min(numbers))
except ValueError:
    print("输入错误，请输入数字")
