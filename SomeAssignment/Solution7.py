lst = list(map(int, input("Enter list elements separated by commas: ").split(',')))
result = []
for i in range(1, len(lst), 2):
    result.append(lst[i])
print(result)
