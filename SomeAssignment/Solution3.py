input_str = input("Enter numbers separated by commas: ")
parts = input_str.split(',')

numbers = []
for p in parts:
    numbers.append(int(p))

result = []
for num in numbers:
    if num > 500:
        break
    if num > 150:
        continue
    if num % 5 == 0:
        result.append(num)

print(result)
