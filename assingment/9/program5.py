def avgr():
	total=0
	i=1
	while(i<=5):
		m=float(input("Enter marks :"))

		total=total+m
		i=i+1
	avg=total/5
	return avg

ret=avgr()
print("avg is :",ret)
