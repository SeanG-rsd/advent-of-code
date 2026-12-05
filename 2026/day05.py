import sys

def press_button(curr, button):
    if button == '[oct]':
        oct = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 8
            oct += mul * d
            mul *= 10
            temp = temp // 8
        return oct
    elif button == '[bksp]':
        return curr // 10
    elif button[1] == '*':
        mul = int(button[2:len(button) - 1])
        return curr * mul
    elif button[1] == '/':
        div = int(button[2:len(button) - 1])
        return curr // div

    op = button.find('->')
    if op != -1:
        fro = int(button[1:op])
        to = int(button[op + 2:len(button) - 1])
        if curr == 0:
            return to
        new = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 10
            if d == fro:
                d = to
            new += mul * d
            mul *= 10
            temp = temp // 10
        return new

    add = int(button[1:len(button) - 1])
    return curr * 10 + add
    

def rythmic_factory(input):
    ops = []

    with open(input, 'r') as file:
        ops = file.readline().split(' ')

    nums = set()

    def dfs(left, curr):
        if left <= 0:
            nums.add(curr)
            return

        for op in ops:
            dfs(left - 1, press_button(curr, op))

    dfs(3, 0)

    print(sum(nums))

def rythmic_factory_part2(input):
    ops = []

    with open(input, 'r') as file:
        ops = file.readline().split(' ')

    nums = set()

    def dfs(curr):
        if curr >= 10000 or curr in nums:
            return
        nums.add(curr)

        for op in ops:
            dfs(press_button(curr, op))

    dfs(0)

    print(sum(nums))

rythmic_factory('day05input.txt')
rythmic_factory_part2('day05input.txt')