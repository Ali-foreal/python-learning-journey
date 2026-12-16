x = int(input())
count = 0
while x != 0 :
    temp = x * (x-1)
    x -= 1
    answer = (temp * x)
    
    
    
    
    count += answer // 5
print(count)
    