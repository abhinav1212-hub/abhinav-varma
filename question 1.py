def is_prime(num):
    if num < 2:
        return False
    i = 2
    while i * i <= num:
        if num % i == 0:
            return False
        i += 1
    return True

start = 100
end = 500

current = start
while current <= end:
    if is_prime(current):
        print(current)
    current += 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  