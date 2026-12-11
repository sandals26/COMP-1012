import random

def isDivisible(x,y):
    if x%y == 0:
        return True
    else:
        return False
    
def isPrime(mayb):
    for i in range(1, 101):
        print(i)
        if isDivisible(mayb,i) and i != mayb and i != 1:
            return False
    return True

def main():
    maybPrime = random.randint(1,101)
    if isPrime(maybPrime):
        print(f"{maybPrime} Its prime")
    else:
        print(f"{maybPrime} Its not prime")

if __name__ == "__main__":
    main()