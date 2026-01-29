def square(x):
	i=1
	res=1
	while(i<=3):
		res=res*x
		i=i+1
	return res
 
x=int(input("Enter number :"))
ret=square(x)
print("Cube is :",ret)                              
