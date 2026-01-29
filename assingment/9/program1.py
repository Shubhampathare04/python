def cheak(x,y,z):
	if x > y and x > z:
		print(x," is greater")
	elif y > z:
		print(y, "is greater") 
	elif z > y:
		print(z, "is greater")
	else:
		print("value are equal")


x=int(input("Enter Number1 :"))
y=int(input("Enter Number2 :"))
z=int(input("Enter Number3 :"))
cheak(x,y,z)

