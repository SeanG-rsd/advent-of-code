import math

def word_pass():
    seed = "rqfdhsgw"
    start = 1298 + 100000000000000
    length = 16

    def get_char(pos):
        if pos < len(seed):
            return seed[pos]
        q = pos - len(seed)
        k = (1 + math.isqrt(1 + 8 * q)) // 2
        o = q - (k - 1) * k // 2
        return get_char(2 * k - 2 - o)

    res = ""
    for i in range(length):
        res += get_char(start - 1 + i)

    print(res)

word_pass()