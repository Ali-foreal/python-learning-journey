i = int(input())
print(i, end=" ") 

while i != 1:
    if i % 2 == 0:
        i //= 2
    
    else:
        i = (i * 3 ) +1
    print(i, end=" ")  