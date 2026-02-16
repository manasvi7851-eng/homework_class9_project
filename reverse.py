num = int(input("Enter your number: "))
num2 = num
rev = 0
while(num > 0):
   digit = num%10
   rev = rev*10+digit
   num = num//10
print(f"The reverse {num2} is {rev}")