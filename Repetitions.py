string = input()

counter = 1
max_counter = 1
previous = string[0]


for st in string[1:]:
    if st == previous:
        counter += 1
        
        
        if counter > max_counter:
            max_counter = counter

        
    else:
        counter = 1
    previous = st      
            
print(max_counter) 