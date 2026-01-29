age=int(input("enter age :"))
weight=int(input("enter weight :"))
hb=float(input("enter HB :"))

if (age>=18 and age<65)and(weight>50)and(hb >12.5):
	print("acsept")
else:
	print("not eligible")
