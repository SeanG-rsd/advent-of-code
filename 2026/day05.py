import sys

# [*7] [*9] [bksp] [0->9] [/3] [1->9] [oct] [3] [5]
def rythmic_factory():
    nums = set()
    memo = set()

    def dfs(left, curr):
        if left == 0:
            nums.add(curr)
            return

        if (left, curr) in memo:
            return

        dfs(left - 1, curr) # none
        dfs(left - 1, curr * 10 + 3) # 3
        dfs(left - 1, curr * 10 + 5) # 5
        dfs(left - 1, curr * 7) # *7
        dfs(left - 1, curr * 9) # *9
        dfs(left - 1, curr // 10) # bksp
        dfs(left - 1, curr // 3) # /3

        new = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 10
            if d == 0:
                d = 9
            new += mul * d
            mul *= 10
            temp = temp // 10
        dfs(left - 1, new) # 0->9
        if curr == 0:
            dfs(left - 1, 9)

        new = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 10
            if d == 1:
                d = 9
            new += mul * d
            mul *= 10
            temp = temp // 10
        dfs(left - 1, new)

        oct = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 8
            oct += mul * d
            mul *= 10
            temp = temp // 8
        dfs(left - 1, oct)

        memo.add((left, curr))

    dfs(3, 0)
    print(sum(nums))

def rythmic_factory_part2():
    nums = set()

    def dfs(curr):
        if curr >= 10000:
            return

        if curr in nums:
            return
        
        nums.add(curr)

        dfs(curr) # none
        dfs(curr * 10 + 3) # 3
        dfs(curr * 10 + 5) # 5
        dfs(curr * 7) # *7
        dfs(curr * 9) # *9
        dfs(curr // 10) # bksp
        dfs(curr // 3) # /3

        new = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 10
            if d == 0:
                d = 9
            new += mul * d
            mul *= 10
            temp = temp // 10
        dfs(new) # 0->9
        if curr == 0:
            dfs(9)

        new = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 10
            if d == 1:
                d = 9
            new += mul * d
            mul *= 10
            temp = temp // 10
        dfs(new)

        oct = 0
        mul = 1
        temp = curr
        while temp > 0:
            d = temp % 8
            oct += mul * d
            mul *= 10
            temp = temp // 8
        dfs(oct)

    dfs(0)
    print(sum(nums))

print(sys.getrecursionlimit())
sys.setrecursionlimit(10000)
# rythmic_factory()
rythmic_factory_part2()