def countDigit(num):
	count = 0
	while num>0:
		count+=1
		num = num//10
	return count


num=int(input("enter num :"))
result=countDigit(num)
print(f"count of digits is {result} in {num}")
