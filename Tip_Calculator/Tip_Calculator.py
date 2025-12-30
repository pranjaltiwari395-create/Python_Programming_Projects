# Tip Calculator 
print("Welcome to the tip calculator!")
total=int(input("What was the total bill ? $"))
tip=int(input("How much tip would you like to give ? (10, 12 or 15) $"))
split=int(input("How many people to spill the bill ? "))
pay=(total+tip)/split
pay=float(pay)
print("Each person should pay : $",pay)
