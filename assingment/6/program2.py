angle1=int(input("Enter angle1"))
angle2=int(input("Enter angle2"))
angle3=int(input("Enter angle3"))

if angle1+angle2+angle3==180 and(angle1==90 or angle2==90 or angle3==90):
	print("Right Angle Tringle")

else:
	print("Not a Right Angle Tringle")

