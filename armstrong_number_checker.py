# 1^3 + 5^3 + 3^3 = 153
num: int = int(input("Enter a number to check armstrong number."))
snum: str = str(num)
tnum: int = 0

for digit in snum:
    tnum += int(digit)**3
if tnum == num:
    print(f"{num} is an armstrong number.")
else:
    print(f"{num} is not an armstrong number.")