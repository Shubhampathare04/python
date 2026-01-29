x=int(input("Enter units"))

if x>=100:
	print("total :",x*5)
elif x<=101 and x>=200:
	print("total :",x*7)
elif x<=201 and x>300:
	print("total :",x*10)
else:
	print("total :",x*15)

