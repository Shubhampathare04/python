def product(n):
	prod=1
	i=1

	while i<=n:
		prod=prod*i
		i+=1
	return prod

num=int(input("Enter num :"))
print("product from 1 to",num,"is",product(num))

