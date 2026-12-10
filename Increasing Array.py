n = int(input())
numbers = list(map(int, input().split()))
moves = 0
for i in range(1, len(numbers)):
    if numbers[i] < numbers[i-1]:
        ekhtelaf = numbers[i-1] - numbers[i]
        numbers[i] += ekhtelaf
        moves += ekhtelaf
print(moves)
