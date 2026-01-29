def sumOf(start,end):
	i=start
	res=0	
	while(i<=end):
		res=res+i
		i=i+1
	return res
start=int(input("Enter Start :"))
end=int(input("Enter end :"))
ret=sumOf(start,end)
print(f"sum of numbers in range {start} and {end} is {ret}")
