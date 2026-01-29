# Create variables
a = 10
b = 5
c = 3

print(f"a = {a} , b = {b} , c = {c}")


result1 = a + b * c
result2 = (a + b) * c
result3 = a ** b // c
result4 = a < b and b > c or a == 10


print(f"a + b * c = {a} + {b} * {c} = {result1}")
print(f"(a + b) * c = ({a} + {b}) * {c} = {result2}")
print(f"a ** b // c = {a} ** {b} // {c} = {result3}")

print("a < b and b > c or a == 10")
print(f"= {a} < {b} and {b} > {c} or {a} == 10")
print(f"= {a < b} and {b > c} or {a == 10}")
print(f"= {a < b and b > c} or {a == 10}")
print(f"= {result4}")

