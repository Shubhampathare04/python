start=int(input("Enter Start :"))
end=int(input("Enter End :"))

num=start
while(num<=end):
	fact=1
	i=1
	while i <= num:
		fact*=i
		i+=1
	print(f"factorial of{num}={fact}")
	num += 1
	
