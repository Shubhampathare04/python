def is_prime(num):
    if num <= 1:
        return False

    temp = 2
    while temp < num:
        if num % temp == 0:
            return False
        temp += 1

    return True


x = int(input("Enter Number: "))

if is_prime(x):
    print(x, "is a prime number")
else:
    print(x, "is a composite number")

