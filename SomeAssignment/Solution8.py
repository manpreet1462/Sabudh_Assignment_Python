a = int(input("Input first number: "))
b = int(input("Input second number: "))
c = int(input("Input third number: "))

if (a <= b <= c) or (c <= b <= a):
    median = b
elif (b <= a <= c) or (c <= a <= b):
    median = a
else:
    median = c
print(median)
