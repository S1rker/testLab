import time


def test(n):
    if n < 5:
        print(n)
        test(n +1)

def fact(n):
    if n == 1:
        return 1
    else:
        return n * fact(n - 1)
    

def factorial(n):
    ans = 1
    for num in range(2, n+1):
        ans *= num
    return ans

def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)

def fibinacci(n):
    f1, f2 = 0, 1
    for i in range(n):
        f1, f2 = f2, f1 + f2
    return f1


def num(n):
    if n == 1:
        return 1
    else:
        return n + num(n - 1)


def thing(n, i = 0):
    length = len(n)
    
    if i < length:
        print(f'{i} {n[i]}')
        thing(n, i + 1)

def listcout(n, path=None):
    if path is None:
        path = []
    if isinstance(n, list):
        for idx, item in enumerate(n):
            listcout(item, path + [idx])
    else:
        print(' '.join(str(p) for p in path), n)

def EuclidGCD(x=252, y = 105):
    while y != 0:
        r = x % y
        x = y
        y = r
    return x


def main():
    #print(fact(5))
    #print(factorial(3))
    #print(num(5))
    #names = ["Adam",["Bob",["Chet","Cat"],"Barb","Bert"],"Alex",["Bea","Bill"],"Ann"] 
    #listcout(names)
    print(EuclidGCD())

if __name__ == "__main__":
    main()