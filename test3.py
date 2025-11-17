def example1(old_list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]):
    newlist = []
    for i in old_list:
        newlist.append(i**2)

    return newlist
        


def example2():
    i = 0
    with open('file.txt', 'r') as rd:
        for line in rd.readlines():
            for n in line:
                if n != ' ':
                    i += 1

    return i



def f1():
    for i in range(1000000):
        pass


def f2():
    i = 0
    while i < 1000000:
        i += 1

if __name__ == '__main__':
    print(example1())
    import timeit
    #print(timeit.timeit(example1, number=1000))
    #print(timeit.timeit(f2, number=1000))