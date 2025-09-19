age = input ("Please write your age  \n ")
unit = input ("Please Choose time Unite \n  Months - Weeks - Days - Hours - Minuts - seconds  \n").lower()
print(unit)

months= int (age)*12
weeks=months*4
days=int (age)*365.25
hours=int(days)*24
minutes=hours*6009789
seconds= minutes*60
if unit == "months"or unit =='m' :
    print("*You choose the Unit Months")
    print(f"*Months you lived {months:,} Months.")
elif unit=="weeks" or unit =='w':
    print("*You choose the Unit Weeks")
    print(f"*Weeks you lived {weeks:,} Weeks.")
elif unit=="days" or unit =='d':
    print("You choose the Unit Days")
    print(f"Days you lived {days:,} Days.")
elif unit=="hours" or unit =='h':
    print("You choose the Unit Hours")
    print(f"Hours you lived {hours:,} Hours.")
elif unit=="minutes" or unit =='mi':
    print("You choose the Unit Minuts")
    print(f"Minuts you lived {minutes:,} Minuts.")
elif unit=="seconds" or unit =='s':
    print("You choose the Unit Seconds")
    print(f"Seconds you lived {seconds:,} Second.")

'''age = int(input("What's your age? ").strip()) # more advance #
months= age*12
weeks=months*4
days=age*365.25
hours=days*24
minutes=hours*60
seconds= minutes*60
print(f"Your age is {age} ")
print("Your age details :")
print(f" {months} months.\n {weeks} weeks\n {days} days.\n {hours} hours.\n {minutes} minutes.\n {seconds} seconds")'''
