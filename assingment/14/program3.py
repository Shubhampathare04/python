def SumOfDigi(num):
	sum = 0
	while num > 0:
		digit=num%10
		sum=sum+digit
		num=num//10
	return sum

num=int(input("Enter num :"))
ret=SumOfDigi(num)
print(f"sum of Digit of {num} is {ret}")
