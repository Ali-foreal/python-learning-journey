numbers =int(input())


    
    
zoj = []

fard = []

javab = []


if numbers == 2 or numbers == 3 :
    print("NO SOLUTION")
    
else:
    
    for n in range(1, numbers+1):
        if n % 2 == 0:
            zoj.append(n)
        
        else:
            fard.append(n)
            
##    for i in zoj:
##        javab.append(i)
        
        
##    for i in fard:
##        javab.append(i)

javab = zoj + fard  
        
print(*javab)
    
    