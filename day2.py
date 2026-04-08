#no of ones in binary representation of a number
def count_ones(n):
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count
#reverse bits
def r(n):
    r=0
    for i in range(32):
        r <<= 1
        r |= n & 1
        n >>= 1
    return r

#pow of 2
def is_pow_of_2(n):
    if n == 0 or n%2 != 0:
        return False
    while n%2 == 0:
        n //= 2
    return n == 1
