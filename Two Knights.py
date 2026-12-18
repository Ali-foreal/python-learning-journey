trys = int(input())

for t in range(1,trys+1):
    total = (t**2)*(t**2 -1)//2
    attacks = 4 * (t-1)*(t-2)
    
    answer = total - attacks
    print(answer)