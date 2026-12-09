trys = int(input())

for t in range(trys):
    a , b = map(int, input().split())
    
    if (a+b) % 3 ==0 and max(a, b) <= (2* min(a, b)):
        print("YES")
        
    else:
        print("NO")
    