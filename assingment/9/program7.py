def fact(n):
	fact=1
	while(n>0):
		fact*=n
		n-=1
	return fact
n=int(input("Enter number :"))
x=fact(n)
print(f"factorial of {n} is :{x}")
