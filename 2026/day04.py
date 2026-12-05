def check(instru, code):
    if len(instru) == 0:
        return False

    valid = True
    chars = list(instru)
    for idx, c in enumerate(code):
        i = idx % len(chars)
        if c != chars[i] and c != '?' and chars[i] != '?':
            valid = False
            break
        if c != '?' and chars[i] == '?':
            chars[i] = c
    return valid

def perilous_pier(input_path):
    barcodes = []

    with open(input_path, "r") as file:
            for l in file:
                line = l.strip()
                barcodes.append(line)

    count = 0
    for barcode in barcodes:
        instru = ""
        
        for b in barcode:
            instru += b
            if check(instru, barcode):
                break
        count += len(instru)

    print(count)

def perilous_pier_part2(input_path):
    barcode = ""

    with open(input_path, "r") as file:
            for l in file:
                line = l.strip()
                barcode += line

    instru = ""

    for b in barcode:
        instru += b
        if check(instru, barcode):
            break

    print(instru) 

perilous_pier('day04input-long.txt')
perilous_pier_part2("day04input-long.txt")