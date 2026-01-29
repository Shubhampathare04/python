row=int(input("Enter no.of rows"))
for i in range(1,row+1):
	num=i
	for j in range(row):
		print(num,end=" ")
		num=num+2
	print()                  
