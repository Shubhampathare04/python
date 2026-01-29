def Composite(num):
	if num<=1:
		return False
	i=2
	while i < num:
		if num % i == 0:
			return True
		i += 1
	return False

n=int(input("Enter Number :"))

if Composite(n):
	print(n,"is a composite")
else:
	print(n,"is not composite")
