# Principle of exclusion and inclusion

n=int(input("Enter value of N: "))
count=n//2+n//3+n//5-n//6-n//10-n//15+n//30
print("Count of numbers divisible by 2, 3 or 5:",count)
