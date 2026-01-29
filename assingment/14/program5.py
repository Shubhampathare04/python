def niven(num):
	sum=0
	while num > 0:
		digit=num%10
		sum=sum+digit
		num=num//10
	return sum
num=int(input("Enter num :"))
ret=niven(num)
if num%ret==0:
	print(f"{num} is a niven number.")
else:
	print(f"{num} is not a niven num")
