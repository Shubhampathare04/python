def square(x):
	i=1
	res=1
	while(i<=2):
		res=res*x
		i=i+1
		return res

x=int(input("Enter number :"))
ret=square(x)
print("Square is :",ret)
