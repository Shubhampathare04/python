x=input("enter char 1 :")
y=input("enter char 2 :")

if ord(x)%2!=0 and ord(y)%2!=0:
	print(ord(x)+ord(y))
else:
	print("sum is even")
