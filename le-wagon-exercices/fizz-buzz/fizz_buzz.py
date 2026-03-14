# Start with some pseudo-code!

# For n from 1 to 100
#    if n is divisible by 3 AND by 5   <-- Starting by special case (15, 30, 45...)
#        print 'fizzbuzz'
#    else if n is divisible by 3
#        print 'fizz'
#    else if n is divisible by 5
#        print 'buzz'
#    else
#        print n

# 1. The loop from 1 to 100
# Note: range(1, 101) stops at 100 because the second number is exclusive
for n in range(1, 101):
    
    # 2. Check the special case first (divisible by 3 AND 5)
    if n % 3 == 0 and n % 5 == 0:
        print("fizzbuzz")
        
    # 3. Check if divisible by 3 only
    elif n % 3 == 0:
        print("fizz")
        
    # 4. Check if divisible by 5 only
    elif n % 5 == 0:
        print("buzz")
        
    # 5. Otherwise, print the number
    else:
        print(n)