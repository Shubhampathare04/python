def vote(age):
	if age>=18:
		print("YOU ARE ELIGIBLE :) ")
	else:
		print("YOU ARE ELIGIBLE AFTER",18-age,"YEARS")


age=int(input("Enter age :"))
vote(age)

