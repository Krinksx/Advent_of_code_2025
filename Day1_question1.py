def increment(count, inc):
    for i in range(inc):
        count = count + 1

        if count > 99: #overflow check
            count = 0

    if count == 0:
            return True, count
        
    return False, count
    
def decrement(count, inc):
    for i in range(inc):
        count = count - 1

        if count < 0: #underflow check
            count = 99

    if count == 0:
            return True, count
        
    return False, count
        
def Main():
    password = 0
    lock_count = 50
    result = 0
    input = None
    inc = None
    raw_input = None
    Character = None
    input_string = None
    
    input = open("Day1_question1_input.txt", "r")
    for line in input:
        raw_input = line.split()
        input_string = raw_input[0]
        Character = input_string[0]
        Value = int(input_string[1:])
        

        if Character == "L": 
            print (f"{lock_count} - {Value}")
            result, lock_count = decrement(lock_count, Value)
            print (lock_count)
            if result == True:
                 password = password + 1
        if Character == "R": 
            print (f"{lock_count} + {Value}")
            result, lock_count = increment(lock_count, Value)
            print (lock_count)
            if result == True:
                 password = password + 1

    print(password)

Main()