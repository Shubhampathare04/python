def perfect(num):
	sum=0
	for x in range (1,num):
		if num%x==0:
			sum=sum+x
	if(sum==num):
		return True
	else:
		return False

num=int(input("Enter Number :"))

if perfect(num):
	print(num,"is perfect number")
else:
	print(num,"is not perfect number")
