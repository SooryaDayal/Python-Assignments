import math
def is_prime(n):
  if n<=1:
    return False
  if n<=3:
    return True
  if n%2==0 or n%3 ==0:
    return False
  i = 5
  while i * i <= n:
    if n % i == 0 or n % (i + 2) == 0:
      return False
    i += 6
  return True

def generate_primes_upto_N(N):
    prime_list = []
    for number in range(2, N + 1):
        if is_prime(number):
            prime_list.append(number)
    return prime_list

result_list = generate_primes_upto_N(83)
print(result_list)