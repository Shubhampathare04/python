x=int(input("Enter Amount"))

if x<1000:
	print("no Discount :(")
elif x<=4999:
	discount=5
elif x>=5000 and x<=9999:
	discount=10
elif x>=10000 and x<=19999:
	discount=20
else:
	discount=30
Final=x-(x*discount/100)
print("Discount applied :",discount,"%")
print("Final Amount :",Final)
