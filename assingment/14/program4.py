def sumOfeven(num):
	sum=0
	while num > 0:
		digit=num%10
		
		if digit %2==0:
			sum=sum+digit
		num=num//10
	return sum
num=int(input("Enter a num :"))
ret=sumOfeven(num)
print(f"sum of digit of {num} is {ret}")	
