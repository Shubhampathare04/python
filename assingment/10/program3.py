:row=int(input("Enter Row"))
k=1
for i in range(row):
	for j in range(row):
		print(k,end=" ")
		k+=2
	print()
	k = k - (2 * row) + 2
