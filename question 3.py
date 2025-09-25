def is_prime(n):                                                            
    if n <= 1:                                                            
        return False                                              
    i = 2                                                            
    while i * i <= n:                                             
        if n % i == 0:                                            
            return False                                          
        i += 1                                                            
    return True                                                            
                                              
# Initialize variables                                            
num = 100                                                            
prime_sum = 0                                                            
                                              
# Loop from 100 to 500                                            
while num <= 500:                                                            
    if is_prime(num):                                             
        prime_sum += num                                          
    num += 1                                                            
                                              
print("Sum of prime numbers from 100 to 500 is:", prime_sum)                                            