arr = [2, 2, 1, 1, 2, 2, 2]

candidate = None
count = 0

for num in arr:
    if count == 0:
        candidate = num

    count += 1 if num == candidate else -1

if arr.count(candidate) > len(arr) // 2:
    print(candidate)
else:
    print("No Majority Element")