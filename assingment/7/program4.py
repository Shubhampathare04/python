i=int(input("whts ut income :"))

if i <= 250000:
	print("tax be paid :0")
elif i >= 250001 and i <=500000:
	print("tax be paid :",(i-250000)*0.05)
elif i >= 500001 and i <=1000000:
	print("tax be paid :",(i-250000)*0.20)
else:
	print("tax be paid :",(i-250000)*0.30)
