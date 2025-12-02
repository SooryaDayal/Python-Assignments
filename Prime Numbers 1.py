import math

def primenumbers_upton(n):
  primenumberslist=[]
  if n<=1:
    return primenumberslist
  for num in range(2, n+1):
    is_prime=True
    for numbers in range(2, int(math.sqrt(num))+1):
      if num % numbers==0:
        is_prime=False
        break
    if is_prime:
        primenumberslist.append(num )

  return primenumberslist

result=primenumbers_upton(83)
print(result)





