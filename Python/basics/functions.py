def calculate_sum(numbers):
    if not numbers:
        print("列表不能为空")
        return None
    total = sum(numbers)
    return total
def find_max(numbers):
    if not numbers:
        print("列表不能为空")
        return None
    a = numbers[0]    
    for i in range(1,len(numbers)):
        if numbers[i] >= a:
            a=numbers[i]
    return a
def find_min(numbers):
    if not numbers:
        print("列表不能为空")
        return None
    a = numbers[0]
    for i in range(1,len(numbers)):
        if numbers[i] <= a:
            a=numbers[i]
    return a
def count_pass(scores):
    #统计成绩大于等于60的人数
    if not scores:
        print("列表不能为空")
        return None
    num = 0
    for i in scores:
        if i >= 60:
            num += 1
    return num
numbers = list(map(int,input("请输入一组数字，用空格分隔：").split()))
print(find_max(numbers))
print(find_min(numbers))
print(count_pass(numbers))