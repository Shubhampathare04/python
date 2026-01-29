def average(*args):
    total = sum(args)
    avg = total / len(args)
    return avg

print(average(10, 20, 30, 40))

