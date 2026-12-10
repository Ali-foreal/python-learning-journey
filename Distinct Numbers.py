import sys

data = list(map(int, sys.stdin.buffer.read().split()))

n = data[0]
numbers = data[1:]

numbers.sort()

count = 0
previous = None

for num in numbers:
    if num != previous:
        count += 1
        previous = num

print(count)