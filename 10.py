arr = [2, 7, 11, 15, 3, 6]
target = 9

seen = set()

for num in arr:
    complement = target - num

    if complement in seen:
        print(complement, num)

    seen.add(num)