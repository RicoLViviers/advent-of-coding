from collections import Counter

with open("2026/day 1/input.txt") as f:
    numbers = [line.strip() for line in f.readlines()]

    counter = Counter(numbers)
    print(counter.most_common(3))
    print("Multiplication of the three most common numbers:", int(counter.most_common(3)[0][0]) * int(counter.most_common(3)[1][0]) * int(counter.most_common(3)[2][0]))

    least_common = counter.most_common()[:-4:-1]
    print(least_common)
    print("Multiplication of the three least common numbers:", int(least_common[0][0]) * int(least_common[1][0]) * int(least_common[2][0]))